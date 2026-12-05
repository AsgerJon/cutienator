"""
QRhiPassResourceTracker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiPassResourceTracker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QRhiShaderResourceBinding

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiBuffer, QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiBuffer = WAIT['QRhiBuffer']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiPassResourceTracker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiPassResourceTracker: a plain Python object
  standing in front of one C++ QRhiPassResourceTracker.

  C++ hands a QRhiPassResourceTracker around as a copy, so every C++
  QRhiPassResourceTracker behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiPassResourceTracker that has a ritual and that
  Python can call so far, 6 names in all: 'isEmpty', 'reset',
  'registerBuffer', 'registerTexture', 'toPassTrackerBufferStage',
  'toPassTrackerTextureStage'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVarLengthFlatMap<QRhiBuffer *, Buffer, 12>
    &QRhiPassResourceTracker::buffers() const': gives
    'QVarLengthFlatMap<QRhiBuffer *, QRhiPassResourceTracker::Buffer, 12>',
    which has no cute class yet.
  - Qt's 'const QVarLengthFlatMap<QRhiTexture *, Texture, 12>
    &QRhiPassResourceTracker::textures() const': gives
    'QVarLengthFlatMap<QRhiTexture *, QRhiPassResourceTracker::Texture, 12>',
    which has no cute class yet.
  - Qt's 'QRhiPassResourceTracker::~QRhiPassResourceTracker()': the
    destructor: Python removes its C++ QRhiPassResourceTracker by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QRhiPassResourceTracker is created at the first use, not by
    'QRhiPassResourceTracker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiPassResourceTracker back gives a copy the ritual
    made for Python, in a new cute QRhiPassResourceTracker.
  - Each name of Qt's QRhiPassResourceTracker that has no cute function yet,
    'buffers', 'textures', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QRhiPassResourceTracker, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BufferAccess(CuteNum):
    """
    The enum 'QRhiPassResourceTracker::BufferAccess' of Qt, with the 7 names
    Qt gives in it.
    """

    BufIndirectDraw = Kee[int](0)
    BufVertexInput = Kee[int](1)
    BufIndexRead = Kee[int](2)
    BufUniformRead = Kee[int](3)
    BufStorageLoad = Kee[int](4)
    BufStorageStore = Kee[int](5)
    BufStorageLoadStore = Kee[int](6)

  class BufferStage(CuteNum):
    """
    The enum 'QRhiPassResourceTracker::BufferStage' of Qt, with the 8 names
    Qt gives in it.
    """

    BufIndirectDrawStage = Kee[int](0)
    BufVertexInputStage = Kee[int](1)
    BufVertexStage = Kee[int](2)
    BufTCStage = Kee[int](3)
    BufTEStage = Kee[int](4)
    BufFragmentStage = Kee[int](5)
    BufComputeStage = Kee[int](6)
    BufGeometryStage = Kee[int](7)

  class TextureAccess(CuteNum):
    """
    The enum 'QRhiPassResourceTracker::TextureAccess' of Qt, with the 8 names
    Qt gives in it.
    """

    TexSample = Kee[int](0)
    TexColorOutput = Kee[int](1)
    TexDepthOutput = Kee[int](2)
    TexDepthResolveOutput = Kee[int](3)
    TexStorageLoad = Kee[int](4)
    TexStorageStore = Kee[int](5)
    TexStorageLoadStore = Kee[int](6)
    TexShadingRate = Kee[int](7)

  class TextureStage(CuteNum):
    """
    The enum 'QRhiPassResourceTracker::TextureStage' of Qt, with the 8 names
    Qt gives in it.
    """

    TexVertexStage = Kee[int](0)
    TexTCStage = Kee[int](1)
    TexTEStage = Kee[int](2)
    TexFragmentStage = Kee[int](3)
    TexColorOutputStage = Kee[int](4)
    TexDepthOutputStage = Kee[int](5)
    TexComputeStage = Kee[int](6)
    TexGeometryStage = Kee[int](7)

  #  The classes Qt writes inside QRhiPassResourceTracker, each a class in
  #  here as in C++.

  class Buffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiPassResourceTracker::Buffer: a plain Python
    object standing in front of one C++ QRhiPassResourceTracker::Buffer.

    C++ hands a QRhiPassResourceTracker::Buffer around as a copy, so every
    C++ QRhiPassResourceTracker::Buffer behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRhiPassResourceTracker::Buffer yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiPassResourceTracker::Buffer that Python can read are attributes, 1 in
    all: 'slot'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiPassResourceTracker::Buffer::~Buffer()': the destructor:
      Python removes its C++ QRhiPassResourceTracker::Buffer by it, and has
      no other use for it.
    - Qt's 'reads the data member BufferAccess
      QRhiPassResourceTracker::Buffer::access': gives the enum
      'QRhiPassResourceTracker::BufferAccess', whose class cannot be named
      here.
    - Qt's 'reads the data member BufferStage
      QRhiPassResourceTracker::Buffer::stage': gives the enum
      'QRhiPassResourceTracker::BufferStage', whose class cannot be named
      here.
    - Qt's 'reads the data member UsageState
      QRhiPassResourceTracker::Buffer::stateAtPassBegin': names
      'QRhiPassResourceTracker::UsageState', which stands beside this class
      inside 'QRhiPassResourceTracker' and cannot be named from here.

    What to expect
    --------------

    - The C++ QRhiPassResourceTracker::Buffer is created at the first use,
      not by 'QRhiPassResourceTracker::Buffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiPassResourceTracker::Buffer back gives a copy
      the ritual made for Python, in a new cute
      QRhiPassResourceTracker::Buffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiPassResourceTracker::Buffer'

    #  Qt's '~QRhiPassResourceTracker::Buffer()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiPassResourceTracker::Buffer
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QRhiPassResourceTracker6BufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiPassResourceTracker::Buffer, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    slot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slot.GET
    def _getSlot(self) -> int:
      """
      Reads Qt's data member 'int QRhiPassResourceTracker::Buffer::slot'.
      """
      #  reads the data member int QRhiPassResourceTracker::Buffer::slot
      return self.uglySide.call(
          'ritual_get_23QRhiPassResourceTracker6Buffer4slot',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slot.SET
    def _setSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiPassResourceTracker::Buffer::slot'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('slot', value, int)
      #  writes the data member int QRhiPassResourceTracker::Buffer::slot
      self.uglySide.call(
          'ritual_set_23QRhiPassResourceTracker6Buffer4slot', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Buffer:
      """
      Gives a new QRhiPassResourceTracker::Buffer made by Qt's copy
      constructor: a C++ QRhiPassResourceTracker::Buffer of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiPassResourceTracker.Buffer(self)

    def __deepcopy__(self, memo: dict) -> Buffer:
      """As '__copy__': C++ copies a QRhiPassResourceTracker::Buffer whole."""
      return QRhiPassResourceTracker.Buffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::Buffer::Buffer()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-buffer.html#Buffer
      """
      #  QRhiPassResourceTracker::Buffer::Buffer()
      self._noteCreation(
          QRhiPassResourceTracker.Buffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRhiPassResourceTracker6BufferC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiPassResourceTracker.Buffer) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::Buffer::Buffer(const
      QRhiPassResourceTracker::Buffer &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-buffer.html#Buffer

      Parameters
      ----------

      other : QRhiPassResourceTracker.Buffer
        Passed on as a value: Qt reads the C++
        QRhiPassResourceTracker::Buffer, which stays Python's own.
      """
      #  QRhiPassResourceTracker::Buffer::Buffer(const
      #      QRhiPassResourceTracker::Buffer &other)
      self._noteCreation(
          QRhiPassResourceTracker.Buffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRhiPassResourceTracker6BufferC1ERKS0_',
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

  class Texture(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiPassResourceTracker::Texture: a plain Python
    object standing in front of one C++ QRhiPassResourceTracker::Texture.

    C++ hands a QRhiPassResourceTracker::Texture around as a copy, so every
    C++ QRhiPassResourceTracker::Texture behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRhiPassResourceTracker::Texture yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiPassResourceTracker::Texture::~Texture()': the destructor:
      Python removes its C++ QRhiPassResourceTracker::Texture by it, and has
      no other use for it.
    - Qt's 'reads the data member TextureAccess
      QRhiPassResourceTracker::Texture::access': gives the enum
      'QRhiPassResourceTracker::TextureAccess', whose class cannot be named
      here.
    - Qt's 'reads the data member TextureStage
      QRhiPassResourceTracker::Texture::stage': gives the enum
      'QRhiPassResourceTracker::TextureStage', whose class cannot be named
      here.
    - Qt's 'reads the data member UsageState
      QRhiPassResourceTracker::Texture::stateAtPassBegin': names
      'QRhiPassResourceTracker::UsageState', which stands beside this class
      inside 'QRhiPassResourceTracker' and cannot be named from here.

    What to expect
    --------------

    - The C++ QRhiPassResourceTracker::Texture is created at the first use,
      not by 'QRhiPassResourceTracker::Texture(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiPassResourceTracker::Texture back gives a copy
      the ritual made for Python, in a new cute
      QRhiPassResourceTracker::Texture.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiPassResourceTracker::Texture'

    #  Qt's '~QRhiPassResourceTracker::Texture()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiPassResourceTracker::Texture
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QRhiPassResourceTracker7TextureD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Texture:
      """
      Gives a new QRhiPassResourceTracker::Texture made by Qt's copy
      constructor: a C++ QRhiPassResourceTracker::Texture of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiPassResourceTracker.Texture(self)

    def __deepcopy__(self, memo: dict) -> Texture:
      """As '__copy__': C++ copies a QRhiPassResourceTracker::Texture whole."""
      return QRhiPassResourceTracker.Texture(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::Texture::Texture()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-texture.html#Texture
      """
      #  QRhiPassResourceTracker::Texture::Texture()
      self._noteCreation(
          QRhiPassResourceTracker.Texture, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRhiPassResourceTracker7TextureC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiPassResourceTracker.Texture) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::Texture::Texture(const
      QRhiPassResourceTracker::Texture &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-texture.html#Texture

      Parameters
      ----------

      other : QRhiPassResourceTracker.Texture
        Passed on as a value: Qt reads the C++
        QRhiPassResourceTracker::Texture, which stays Python's own.
      """
      #  QRhiPassResourceTracker::Texture::Texture(const
      #      QRhiPassResourceTracker::Texture &other)
      self._noteCreation(
          QRhiPassResourceTracker.Texture, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRhiPassResourceTracker7TextureC1ERKS0_',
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

  class UsageState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiPassResourceTracker::UsageState: a plain Python
    object standing in front of one C++ QRhiPassResourceTracker::UsageState.

    C++ hands a QRhiPassResourceTracker::UsageState around as a copy, so
    every C++ QRhiPassResourceTracker::UsageState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiPassResourceTracker::UsageState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiPassResourceTracker::UsageState that Python can read are attributes,
    3 in all: 'layout', 'access', 'stage'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiPassResourceTracker::UsageState::~UsageState()': the
      destructor: Python removes its C++ QRhiPassResourceTracker::UsageState
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiPassResourceTracker::UsageState is created at the first
      use, not by 'QRhiPassResourceTracker::UsageState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiPassResourceTracker::UsageState back gives a
      copy the ritual made for Python, in a new cute
      QRhiPassResourceTracker::UsageState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiPassResourceTracker::UsageState'

    #  Qt's '~QRhiPassResourceTracker::UsageState()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiPassResourceTracker::UsageState
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QRhiPassResourceTracker10UsageStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiPassResourceTracker::UsageState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    layout = Field()
    access = Field()
    stage = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layout.GET
    def _getLayout(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiPassResourceTracker::UsageState::layout'.
      """
      #  reads the data member int
      #      QRhiPassResourceTracker::UsageState::layout
      return self.uglySide.call(
          'ritual_get_23QRhiPassResourceTracker10UsageState6layout',
      )

    @access.GET
    def _getAccess(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiPassResourceTracker::UsageState::access'.
      """
      #  reads the data member int
      #      QRhiPassResourceTracker::UsageState::access
      return self.uglySide.call(
          'ritual_get_23QRhiPassResourceTracker10UsageState6access',
      )

    @stage.GET
    def _getStage(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiPassResourceTracker::UsageState::stage'.
      """
      #  reads the data member int QRhiPassResourceTracker::UsageState::stage
      return self.uglySide.call(
          'ritual_get_23QRhiPassResourceTracker10UsageState5stage',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layout.SET
    def _setLayout(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiPassResourceTracker::UsageState::layout'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layout', value, int)
      #  writes the data member int
      #      QRhiPassResourceTracker::UsageState::layout
      self.uglySide.call(
          'ritual_set_23QRhiPassResourceTracker10UsageState6layout', value,
      )

    @access.SET
    def _setAccess(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiPassResourceTracker::UsageState::access'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('access', value, int)
      #  writes the data member int
      #      QRhiPassResourceTracker::UsageState::access
      self.uglySide.call(
          'ritual_set_23QRhiPassResourceTracker10UsageState6access', value,
      )

    @stage.SET
    def _setStage(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiPassResourceTracker::UsageState::stage'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stage', value, int)
      #  writes the data member int
      #      QRhiPassResourceTracker::UsageState::stage
      self.uglySide.call(
          'ritual_set_23QRhiPassResourceTracker10UsageState5stage', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UsageState:
      """
      Gives a new QRhiPassResourceTracker::UsageState made by Qt's copy
      constructor: a C++ QRhiPassResourceTracker::UsageState of its own,
      which Python owns, holding what this one holds.
      """
      return QRhiPassResourceTracker.UsageState(self)

    def __deepcopy__(self, memo: dict) -> UsageState:
      """As '__copy__': C++ copies a QRhiPassResourceTracker::UsageState whole."""
      return QRhiPassResourceTracker.UsageState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::UsageState::UsageState()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-usagestate.html
      """
      #  QRhiPassResourceTracker::UsageState::UsageState()
      self._noteCreation(
          QRhiPassResourceTracker.UsageState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRhiPassResourceTracker10UsageStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiPassResourceTracker.UsageState) -> None:
      """
      Notes what was given, for Qt's
      'QRhiPassResourceTracker::UsageState::UsageState(const
      QRhiPassResourceTracker::UsageState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhipassresourcetracker-usagestate.html

      Parameters
      ----------

      other : QRhiPassResourceTracker.UsageState
        Passed on as a value: Qt reads the C++
        QRhiPassResourceTracker::UsageState, which stays Python's own.
      """
      #  QRhiPassResourceTracker::UsageState::UsageState(const
      #      QRhiPassResourceTracker::UsageState &other)
      self._noteCreation(
          QRhiPassResourceTracker.UsageState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN23QRhiPassResourceTracker10UsageStateC1ERKS0_',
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

  @staticmethod
  @overload(QRhiShaderResourceBinding.StageFlags)
  def toPassTrackerBufferStage(
      stages: QRhiShaderResourceBinding.StageFlags,
  ) -> BufferStage:
    """
    Calls Qt's 'BufferStage
    QRhiPassResourceTracker::toPassTrackerBufferStage(
    QRhiShaderResourceBinding::StageFlags stages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html

    Parameters
    ----------

    stages : QRhiShaderResourceBinding.StageFlags
      Passed on as its number.

    Returns
    -------

    BufferStage
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'BufferStage(number)'
      gives.
    """
    #  BufferStage QRhiPassResourceTracker::toPassTrackerBufferStage(
    #      QRhiShaderResourceBinding::StageFlags stages)
    return QRhiPassResourceTracker.BufferStage(Rituals.callFrom(
        'QtGui',
        'ritual_ZN23QRhiPassResourceTracker24toPassTrackerBufferStageE6QFla'
        'gsIN25QRhiShaderResourceBinding9StageFlagEE',
        stages.value,
    ))

  @staticmethod
  @overload(QRhiShaderResourceBinding.StageFlags)
  def toPassTrackerTextureStage(
      stages: QRhiShaderResourceBinding.StageFlags,
  ) -> TextureStage:
    """
    Calls Qt's 'TextureStage
    QRhiPassResourceTracker::toPassTrackerTextureStage(
    QRhiShaderResourceBinding::StageFlags stages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html

    Parameters
    ----------

    stages : QRhiShaderResourceBinding.StageFlags
      Passed on as its number.

    Returns
    -------

    TextureStage
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TextureStage(number)'
      gives.
    """
    #  TextureStage QRhiPassResourceTracker::toPassTrackerTextureStage(
    #      QRhiShaderResourceBinding::StageFlags stages)
    return QRhiPassResourceTracker.TextureStage(Rituals.callFrom(
        'QtGui',
        'ritual_ZN23QRhiPassResourceTracker25toPassTrackerTextureStageE6QFl'
        'agsIN25QRhiShaderResourceBinding9StageFlagEE',
        stages.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiPassResourceTracker'

  #  Qt's '~QRhiPassResourceTracker()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiPassResourceTracker behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRhiPassResourceTrackerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QRhiPassResourceTracker::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html#isEmpty
    """
    #  bool QRhiPassResourceTracker::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK23QRhiPassResourceTracker7isEmptyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiPassResourceTracker:
    """
    Gives a new QRhiPassResourceTracker made by Qt's copy constructor: a C++
    QRhiPassResourceTracker of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiPassResourceTracker(self)

  def __deepcopy__(self, memo: dict) -> QRhiPassResourceTracker:
    """As '__copy__': C++ copies a QRhiPassResourceTracker whole."""
    return QRhiPassResourceTracker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiPassResourceTracker::QRhiPassResourceTracker()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html
    """
    #  QRhiPassResourceTracker::QRhiPassResourceTracker()
    self._noteCreation(QRhiPassResourceTracker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiPassResourceTrackerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiPassResourceTracker) -> None:
    """
    Notes what was given, for Qt's
    'QRhiPassResourceTracker::QRhiPassResourceTracker(const
    QRhiPassResourceTracker &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html

    Parameters
    ----------

    other : QRhiPassResourceTracker
      Passed on as a value: Qt reads the C++ QRhiPassResourceTracker, which
      stays Python's own.
    """
    #  QRhiPassResourceTracker::QRhiPassResourceTracker(const
    #      QRhiPassResourceTracker &other)
    self._noteCreation(QRhiPassResourceTracker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiPassResourceTrackerC1ERKS_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QRhiPassResourceTracker::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhipassresourcetracker.html#reset
    """
    #  void QRhiPassResourceTracker::reset()
    self.uglySide.call('ritual_ZN23QRhiPassResourceTracker5resetEv')

  @overload(QRhiBuffer, int, int, int, UsageState)
  @overload(QRhiBuffer, int, int, NoneType, UsageState)
  @overload(QRhiBuffer, int, NoneType, int, UsageState)
  @overload(QRhiBuffer, int, NoneType, NoneType, UsageState)
  @overload(NoneType, int, int, int, UsageState)
  @overload(NoneType, int, int, NoneType, UsageState)
  @overload(NoneType, int, NoneType, int, UsageState)
  @overload(NoneType, int, NoneType, NoneType, UsageState)
  def registerBuffer(
      self,
      buf: Optional[QRhiBuffer],
      slot: int,
      access: Optional[int],
      stage: Optional[int],
      state: UsageState,
  ) -> None:
    """
    Calls Qt's 'void QRhiPassResourceTracker::registerBuffer(QRhiBuffer *buf,
    int slot, BufferAccess *access, BufferStage *stage, const UsageState
    &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html#registerBuffer

    Parameters
    ----------

    buf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : int
      Passed on as it is.

    access : Optional[int]
      The address of a 'QRhiPassResourceTracker::BufferAccess', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    stage : Optional[int]
      The address of a 'QRhiPassResourceTracker::BufferStage', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    state : UsageState
      Passed on as a value: Qt reads the C++
      QRhiPassResourceTracker::UsageState, which stays Python's own.
    """
    #  void QRhiPassResourceTracker::registerBuffer(QRhiBuffer *buf, int
    #      slot, BufferAccess *access, BufferStage *stage, const UsageState
    #      &state)
    self.uglySide.call(
        'ritual_ZN23QRhiPassResourceTracker14registerBufferEP10QRhiBufferiP'
        'NS_12BufferAccessEPNS_11BufferStageERKNS_10UsageStateE',
        self._addressOf(buf), slot, access, stage, self._valueOf(state),
    )

  @overload(QRhiTexture, int, int, UsageState)
  @overload(QRhiTexture, int, NoneType, UsageState)
  @overload(QRhiTexture, NoneType, int, UsageState)
  @overload(QRhiTexture, NoneType, NoneType, UsageState)
  @overload(NoneType, int, int, UsageState)
  @overload(NoneType, int, NoneType, UsageState)
  @overload(NoneType, NoneType, int, UsageState)
  @overload(NoneType, NoneType, NoneType, UsageState)
  def registerTexture(
      self,
      tex: Optional[QRhiTexture],
      access: Optional[int],
      stage: Optional[int],
      state: UsageState,
  ) -> None:
    """
    Calls Qt's 'void QRhiPassResourceTracker::registerTexture(QRhiTexture
    *tex, TextureAccess *access, TextureStage *stage, const UsageState
    &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhipassresourcetracker.html#registerTexture

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : Optional[int]
      The address of a 'QRhiPassResourceTracker::TextureAccess', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    stage : Optional[int]
      The address of a 'QRhiPassResourceTracker::TextureStage', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    state : UsageState
      Passed on as a value: Qt reads the C++
      QRhiPassResourceTracker::UsageState, which stays Python's own.
    """
    #  void QRhiPassResourceTracker::registerTexture(QRhiTexture *tex,
    #      TextureAccess *access, TextureStage *stage, const UsageState
    #      &state)
    self.uglySide.call(
        'ritual_ZN23QRhiPassResourceTracker15registerTextureEP11QRhiTexture'
        'PNS_13TextureAccessEPNS_12TextureStageERKNS_10UsageStateE',
        self._addressOf(tex), access, stage, self._valueOf(state),
    )

  @staticmethod
  def buffers(*__, **_) -> Never:
    """
    Qt's 'const QVarLengthFlatMap<QRhiBuffer *, Buffer, 12>
    &QRhiPassResourceTracker::buffers() const': gives
    'QVarLengthFlatMap<QRhiBuffer *, QRhiPassResourceTracker::Buffer, 12>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRhiPassResourceTracker.buffers' has no cute function yet. Qt's "
        "'const QVarLengthFlatMap<QRhiBuffer *, Buffer, 12> "
        "&QRhiPassResourceTracker::buffers() const': gives "
        "'QVarLengthFlatMap<QRhiBuffer *, QRhiPassResourceTracker::Buffer, "
        "12>', which has no cute class yet.")

  @staticmethod
  def textures(*__, **_) -> Never:
    """
    Qt's 'const QVarLengthFlatMap<QRhiTexture *, Texture, 12>
    &QRhiPassResourceTracker::textures() const': gives
    'QVarLengthFlatMap<QRhiTexture *, QRhiPassResourceTracker::Texture, 12>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRhiPassResourceTracker.textures' has no cute function yet. Qt's "
        "'const QVarLengthFlatMap<QRhiTexture *, Texture, 12> "
        "&QRhiPassResourceTracker::textures() const': gives "
        "'QVarLengthFlatMap<QRhiTexture *, "
        "QRhiPassResourceTracker::Texture, 12>', which has no cute class "
        "yet.")


#  Qt's 'QList<QRhiPassResourceTracker>': the list of
#  QRhiPassResourceTracker, which 'QList[QRhiPassResourceTracker]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QRhiPassResourceTracker.
QList.createSpecialization(
    QRhiPassResourceTracker, 'value',
    make='ritual_list_make_QRhiPassResourceTracker',
    add='ritual_list_add_QRhiPassResourceTracker',
    size='ritual_list_size_QRhiPassResourceTracker',
    at='ritual_list_at_QRhiPassResourceTracker',
    drop='ritual_list_drop_QRhiPassResourceTracker',
)
