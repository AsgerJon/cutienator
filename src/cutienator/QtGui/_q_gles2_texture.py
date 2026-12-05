"""
QGles2Texture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2Texture to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QGles2Texture(QRhiTexture):
  """
  The cute side of Qt's QGles2Texture: a plain Python object standing in
  front of one C++ QGles2Texture.

  It is built on the cute 'QRhiTexture', as Qt's QGles2Texture is built on
  Qt's QRhiTexture, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2Texture that has a ritual and that Python can
  call so far, 4 names in all: 'destroy', 'create', 'createFrom',
  'nativeTexture'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QGles2Texture that Python can read are attributes, 14 in all: 'texture',
  'owns', 'target', 'glintformat', 'glsizedintformat', 'glformat', 'gltype',
  'samplerState', 'specified', 'zeroInitialized', 'mipLevelCount', 'samples',
  'usageState', 'generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2Texture::~QGles2Texture()': the destructor: Python never
    removes a C++ QGles2Texture.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 leans on 'QRHI_LOG_INFO()', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken.

  What to expect
  --------------

  - The C++ QGles2Texture is created at the first use, not by
    'QGles2Texture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2Texture.
  - Each name of Qt's QGles2Texture that has no cute function yet,
    '__init__', 'prepareCreate', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QGles2Texture, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Access(CuteNum):
    """
    The enum 'QGles2Texture::Access' of Qt, with the 8 names Qt gives in it.
    """

    AccessNone = Kee[int](0)
    AccessSample = Kee[int](1)
    AccessFramebuffer = Kee[int](2)
    AccessStorageRead = Kee[int](3)
    AccessStorageWrite = Kee[int](4)
    AccessStorageReadWrite = Kee[int](5)
    AccessUpdate = Kee[int](6)
    AccessRead = Kee[int](7)

  #  The classes Qt writes inside QGles2Texture, each a class in here as in
  #  C++.

  class UsageState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGles2Texture::UsageState: a plain Python object
    standing in front of one C++ QGles2Texture::UsageState.

    C++ hands a QGles2Texture::UsageState around as a copy, so every C++
    QGles2Texture::UsageState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QGles2Texture::UsageState yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2Texture::UsageState::~UsageState()': the destructor: Python
      removes its C++ QGles2Texture::UsageState by it, and has no other use
      for it.
    - Qt's 'reads the data member Access QGles2Texture::UsageState::access':
      gives the enum 'QGles2Texture::Access', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QGles2Texture::UsageState is created at the first use, not by
      'QGles2Texture::UsageState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2Texture::UsageState back gives a copy the
      ritual made for Python, in a new cute QGles2Texture::UsageState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGles2Texture::UsageState'

    #  Qt's '~QGles2Texture::UsageState()'. Naming it makes this a value
    #  class: Python owns every C++ QGles2Texture::UsageState behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QGles2Texture10UsageStateD1Ev'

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

    def __copy__(self) -> UsageState:
      """
      Gives a new QGles2Texture::UsageState made by Qt's copy constructor: a
      C++ QGles2Texture::UsageState of its own, which Python owns, holding
      what this one holds.
      """
      return QGles2Texture.UsageState(self)

    def __deepcopy__(self, memo: dict) -> UsageState:
      """As '__copy__': C++ copies a QGles2Texture::UsageState whole."""
      return QGles2Texture.UsageState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2Texture::UsageState::UsageState()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2texture-usagestate.html#UsageState
      """
      #  QGles2Texture::UsageState::UsageState()
      self._noteCreation(QGles2Texture.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QGles2Texture10UsageStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QGles2Texture.UsageState) -> None:
      """
      Notes what was given, for Qt's
      'QGles2Texture::UsageState::UsageState(const QGles2Texture::UsageState
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2texture-usagestate.html#UsageState

      Parameters
      ----------

      other : QGles2Texture.UsageState
        Passed on as a value: Qt reads the C++ QGles2Texture::UsageState,
        which stays Python's own.
      """
      #  QGles2Texture::UsageState::UsageState(const
      #      QGles2Texture::UsageState &other)
      self._noteCreation(QGles2Texture.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QGles2Texture10UsageStateC1ERKS0_',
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
  __qt_class__ = 'QGles2Texture'

  #  A C++ QGles2Texture Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2Texture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2Texture, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  texture = Field()
  owns = Field()
  target = Field()
  glintformat = Field()
  glsizedintformat = Field()
  glformat = Field()
  gltype = Field()
  samplerState = Field()
  specified = Field()
  zeroInitialized = Field()
  mipLevelCount = Field()
  samples = Field()
  usageState = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.GET
  def _getTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint QGles2Texture::texture'.
    """
    #  reads the data member GLuint QGles2Texture::texture
    return self.uglySide.call('ritual_get_13QGles2Texture7texture')

  @owns.GET
  def _getOwns(self) -> bool:
    """
    Reads Qt's data member 'bool QGles2Texture::owns'.
    """
    #  reads the data member bool QGles2Texture::owns
    return self.uglySide.call('ritual_get_13QGles2Texture4owns')

  @target.GET
  def _getTarget(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Texture::target'.
    """
    #  reads the data member GLenum QGles2Texture::target
    return self.uglySide.call('ritual_get_13QGles2Texture6target')

  @glintformat.GET
  def _getGlintformat(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Texture::glintformat'.
    """
    #  reads the data member GLenum QGles2Texture::glintformat
    return self.uglySide.call('ritual_get_13QGles2Texture11glintformat')

  @glsizedintformat.GET
  def _getGlsizedintformat(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Texture::glsizedintformat'.
    """
    #  reads the data member GLenum QGles2Texture::glsizedintformat
    return self.uglySide.call('ritual_get_13QGles2Texture16glsizedintformat')

  @glformat.GET
  def _getGlformat(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Texture::glformat'.
    """
    #  reads the data member GLenum QGles2Texture::glformat
    return self.uglySide.call('ritual_get_13QGles2Texture8glformat')

  @gltype.GET
  def _getGltype(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Texture::gltype'.
    """
    #  reads the data member GLenum QGles2Texture::gltype
    return self.uglySide.call('ritual_get_13QGles2Texture6gltype')

  @samplerState.GET
  def _getSamplerState(self) -> QGles2SamplerData:
    """
    Reads Qt's data member 'QGles2SamplerData QGles2Texture::samplerState' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGles2Texture. It keeps this object alive while
    it is held.
    """
    #  reads the data member QGles2SamplerData QGles2Texture::samplerState
    address = self.uglySide.call('ritual_get_13QGles2Texture12samplerState')
    from . import QGles2SamplerData
    return QGles2SamplerData._cuteInside(address, self)

  @specified.GET
  def _getSpecified(self) -> bool:
    """
    Reads Qt's data member 'bool QGles2Texture::specified'.
    """
    #  reads the data member bool QGles2Texture::specified
    return self.uglySide.call('ritual_get_13QGles2Texture9specified')

  @zeroInitialized.GET
  def _getZeroInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QGles2Texture::zeroInitialized'.
    """
    #  reads the data member bool QGles2Texture::zeroInitialized
    return self.uglySide.call('ritual_get_13QGles2Texture15zeroInitialized')

  @mipLevelCount.GET
  def _getMipLevelCount(self) -> int:
    """
    Reads Qt's data member 'int QGles2Texture::mipLevelCount'.
    """
    #  reads the data member int QGles2Texture::mipLevelCount
    return self.uglySide.call('ritual_get_13QGles2Texture13mipLevelCount')

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QGles2Texture::samples'.
    """
    #  reads the data member int QGles2Texture::samples
    return self.uglySide.call('ritual_get_13QGles2Texture7samples')

  @usageState.GET
  def _getUsageState(self) -> UsageState:
    """
    Reads Qt's data member 'QGles2Texture::UsageState
    QGles2Texture::usageState' in place: what it gives stands for the member
    itself, and a change made through it changes this QGles2Texture. It keeps
    this object alive while it is held.
    """
    #  reads the data member UsageState QGles2Texture::usageState
    address = self.uglySide.call('ritual_get_13QGles2Texture10usageState')
    return QGles2Texture.UsageState._cuteInside(address, self)

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QGles2Texture::generation'.
    """
    #  reads the data member uint QGles2Texture::generation
    return self.uglySide.call('ritual_get_13QGles2Texture10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @texture.SET
  def _setTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QGles2Texture::texture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('texture', value, int)
    #  writes the data member GLuint QGles2Texture::texture
    self.uglySide.call('ritual_set_13QGles2Texture7texture', value)

  @owns.SET
  def _setOwns(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGles2Texture::owns'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('owns', value, bool)
    #  writes the data member bool QGles2Texture::owns
    self.uglySide.call('ritual_set_13QGles2Texture4owns', value)

  @target.SET
  def _setTarget(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Texture::target'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('target', value, int)
    #  writes the data member GLenum QGles2Texture::target
    self.uglySide.call('ritual_set_13QGles2Texture6target', value)

  @glintformat.SET
  def _setGlintformat(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Texture::glintformat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glintformat', value, int)
    #  writes the data member GLenum QGles2Texture::glintformat
    self.uglySide.call('ritual_set_13QGles2Texture11glintformat', value)

  @glsizedintformat.SET
  def _setGlsizedintformat(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Texture::glsizedintformat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glsizedintformat', value, int)
    #  writes the data member GLenum QGles2Texture::glsizedintformat
    self.uglySide.call('ritual_set_13QGles2Texture16glsizedintformat', value)

  @glformat.SET
  def _setGlformat(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Texture::glformat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glformat', value, int)
    #  writes the data member GLenum QGles2Texture::glformat
    self.uglySide.call('ritual_set_13QGles2Texture8glformat', value)

  @gltype.SET
  def _setGltype(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Texture::gltype'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gltype', value, int)
    #  writes the data member GLenum QGles2Texture::gltype
    self.uglySide.call('ritual_set_13QGles2Texture6gltype', value)

  @samplerState.SET
  def _setSamplerState(self, value: QGles2SamplerData) -> None:
    """
    Writes Qt's data member 'QGles2SamplerData QGles2Texture::samplerState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGles2SamplerData
    if not isinstance(value, QGles2SamplerData):
      raise TypeException('samplerState', value, QGles2SamplerData)
    #  writes the data member QGles2SamplerData QGles2Texture::samplerState
    self.uglySide.call(
        'ritual_set_13QGles2Texture12samplerState', self._valueOf(value),
    )

  @specified.SET
  def _setSpecified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGles2Texture::specified'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('specified', value, bool)
    #  writes the data member bool QGles2Texture::specified
    self.uglySide.call('ritual_set_13QGles2Texture9specified', value)

  @zeroInitialized.SET
  def _setZeroInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGles2Texture::zeroInitialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('zeroInitialized', value, bool)
    #  writes the data member bool QGles2Texture::zeroInitialized
    self.uglySide.call('ritual_set_13QGles2Texture15zeroInitialized', value)

  @mipLevelCount.SET
  def _setMipLevelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2Texture::mipLevelCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipLevelCount', value, int)
    #  writes the data member int QGles2Texture::mipLevelCount
    self.uglySide.call('ritual_set_13QGles2Texture13mipLevelCount', value)

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2Texture::samples'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QGles2Texture::samples
    self.uglySide.call('ritual_set_13QGles2Texture7samples', value)

  @usageState.SET
  def _setUsageState(self, value: UsageState) -> None:
    """
    Writes Qt's data member 'QGles2Texture::UsageState
    QGles2Texture::usageState'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QGles2Texture.UsageState):
      raise TypeException('usageState', value, QGles2Texture.UsageState)
    #  writes the data member UsageState QGles2Texture::usageState
    self.uglySide.call(
        'ritual_set_13QGles2Texture10usageState', self._valueOf(value),
    )

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGles2Texture::generation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QGles2Texture::generation
    self.uglySide.call('ritual_set_13QGles2Texture10generation', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QGles2Texture::QGles2Texture(QRhiImplementation *rhi, Format
    format, const QSize &pixelSize, int depth, int arraySize, int
    sampleCount, Flags flags)': leans on 'QRHI_LOG_INFO()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QGles2Texture.__init__' has no cute function yet. Qt's "
        "'QGles2Texture::QGles2Texture(QRhiImplementation *rhi, Format "
        "format, const QSize &pixelSize, int depth, int arraySize, int "
        "sampleCount, Flags flags)': leans on 'QRHI_LOG_INFO()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QGles2Texture::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2texture.html#destroy
    """
    #  void QGles2Texture::destroy()
    ritual = 'ritual_ZN13QGles2Texture7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QGles2Texture7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QGles2Texture::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2texture.html#create
    """
    #  bool QGles2Texture::create()
    return self.uglySide.call('ritual_ZN13QGles2Texture6createEv')

  @overload(QRhiTexture.NativeTexture)
  def createFrom(self, src: QRhiTexture.NativeTexture) -> bool:
    """
    Calls Qt's 'bool QGles2Texture::createFrom(NativeTexture src)'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2texture.html#createFrom

    Parameters
    ----------

    src : QRhiTexture.NativeTexture
      Passed on as a value: Qt reads the C++ QRhiTexture::NativeTexture,
      which stays Python's own.
    """
    #  bool QGles2Texture::createFrom(NativeTexture src)
    return self.uglySide.call(
        'ritual_ZN13QGles2Texture10createFromEN11QRhiTexture13NativeTexture'
        'E',
        self._valueOf(src),
    )

  def nativeTexture(self) -> QRhiTexture.NativeTexture:
    """
    Calls Qt's 'NativeTexture QGles2Texture::nativeTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2texture.html#nativeTexture

    Returns
    -------

    QRhiTexture.NativeTexture
      A new cute QRhiTexture::NativeTexture around the copy Qt gave back.
      Python owns it.
    """
    #  NativeTexture QGles2Texture::nativeTexture()
    ritual = 'ritual_ZN13QGles2Texture13nativeTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QGles2Texture13nativeTextureEv'
    address = self.uglySide.call(ritual)
    return QRhiTexture.NativeTexture._cuteOwning(address)

  @staticmethod
  def prepareCreate(*__, **_) -> Never:
    """
    Qt's 'bool QGles2Texture::prepareCreate(QSize *adjustedSize)': leans on
    'QRHI_LOG_INFO()', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGles2Texture.prepareCreate' has no cute function yet. Qt's 'bool "
        "QGles2Texture::prepareCreate(QSize *adjustedSize)': leans on "
        "'QRHI_LOG_INFO()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
