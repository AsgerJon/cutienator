"""
QVkTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkTexture to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QVkTexture(QRhiTexture):
  """
  The cute side of Qt's QVkTexture: a plain Python object standing in front
  of one C++ QVkTexture.

  It is built on the cute 'QRhiTexture', as Qt's QVkTexture is built on Qt's
  QRhiTexture, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkTexture that has a ritual and that Python can
  call so far, 5 names in all: 'destroy', 'create', 'createFrom',
  'nativeTexture', 'setNativeLayout'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QVkTexture that Python can read are attributes, 8 in all: 'image',
  'imageView', 'imageAlloc', 'owns', 'usageState', 'mipLevelCount',
  'lastActiveFrameSlot', 'generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkTexture::~QVkTexture()': the destructor: Python never removes a
    C++ QVkTexture.
  - Qt's 'writes the data member VkImage QVkTexture::image': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkImageView QVkTexture::imageView': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVkAlloc QVkTexture::imageAlloc': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QVkTexture.

  What to expect
  --------------

  - The C++ QVkTexture is created at the first use, not by 'QVkTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkTexture.
  - Each name of Qt's QVkTexture that has no cute function yet, '__init__',
    'finishCreate', 'perLevelImageViewForLoadStore', 'prepareCreate', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QVkTexture, each a class in here as in C++.

  class UsageState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkTexture::UsageState: a plain Python object
    standing in front of one C++ QVkTexture::UsageState.

    C++ hands a QVkTexture::UsageState around as a copy, so every C++
    QVkTexture::UsageState behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkTexture::UsageState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVkTexture::UsageState that Python can read are attributes, 2 in all:
    'access', 'stage'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkTexture::UsageState::~UsageState()': the destructor: Python
      removes its C++ QVkTexture::UsageState by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QVkTexture::UsageState is created at the first use, not by
      'QVkTexture::UsageState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkTexture::UsageState back gives a copy the ritual
      made for Python, in a new cute QVkTexture::UsageState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkTexture::UsageState'

    #  Qt's '~QVkTexture::UsageState()'. Naming it makes this a value class:
    #  Python owns every C++ QVkTexture::UsageState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QVkTexture10UsageStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVkTexture::UsageState, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    access = Field()
    stage = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @access.GET
    def _getAccess(self) -> int:
      """
      Reads Qt's data member 'VkAccessFlags QVkTexture::UsageState::access'.
      """
      #  reads the data member VkAccessFlags QVkTexture::UsageState::access
      return self.uglySide.call('ritual_get_10QVkTexture10UsageState6access')

    @stage.GET
    def _getStage(self) -> int:
      """
      Reads Qt's data member 'VkPipelineStageFlags
      QVkTexture::UsageState::stage'.
      """
      #  reads the data member VkPipelineStageFlags
      #      QVkTexture::UsageState::stage
      return self.uglySide.call('ritual_get_10QVkTexture10UsageState5stage')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @access.SET
    def _setAccess(self, value: int) -> None:
      """
      Writes Qt's data member 'VkAccessFlags QVkTexture::UsageState::access'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('access', value, int)
      #  writes the data member VkAccessFlags QVkTexture::UsageState::access
      self.uglySide.call('ritual_set_10QVkTexture10UsageState6access', value)

    @stage.SET
    def _setStage(self, value: int) -> None:
      """
      Writes Qt's data member 'VkPipelineStageFlags
      QVkTexture::UsageState::stage'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stage', value, int)
      #  writes the data member VkPipelineStageFlags
      #      QVkTexture::UsageState::stage
      self.uglySide.call('ritual_set_10QVkTexture10UsageState5stage', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UsageState:
      """
      Gives a new QVkTexture::UsageState made by Qt's copy constructor: a C++
      QVkTexture::UsageState of its own, which Python owns, holding what this
      one holds.
      """
      return QVkTexture.UsageState(self)

    def __deepcopy__(self, memo: dict) -> UsageState:
      """As '__copy__': C++ copies a QVkTexture::UsageState whole."""
      return QVkTexture.UsageState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QVkTexture::UsageState::UsageState()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvktexture-usagestate.html#UsageState
      """
      #  QVkTexture::UsageState::UsageState()
      self._noteCreation(QVkTexture.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QVkTexture10UsageStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVkTexture.UsageState) -> None:
      """
      Notes what was given, for Qt's
      'QVkTexture::UsageState::UsageState(const QVkTexture::UsageState
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvktexture-usagestate.html#UsageState

      Parameters
      ----------

      other : QVkTexture.UsageState
        Passed on as a value: Qt reads the C++ QVkTexture::UsageState, which
        stays Python's own.
      """
      #  QVkTexture::UsageState::UsageState(const QVkTexture::UsageState
      #      &other)
      self._noteCreation(QVkTexture.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QVkTexture10UsageStateC1ERKS0_',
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
  __qt_class__ = 'QVkTexture'

  #  A C++ QVkTexture Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkTexture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkTexture, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  image = Field()
  imageView = Field()
  imageAlloc = Field()
  owns = Field()
  usageState = Field()
  mipLevelCount = Field()
  lastActiveFrameSlot = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @image.GET
  def _getImage(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImage QVkTexture::image'.
    """
    #  reads the data member VkImage QVkTexture::image
    return self.uglySide.call('ritual_get_10QVkTexture5image')

  @imageView.GET
  def _getImageView(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkImageView QVkTexture::imageView'.
    """
    #  reads the data member VkImageView QVkTexture::imageView
    return self.uglySide.call('ritual_get_10QVkTexture9imageView')

  @imageAlloc.GET
  def _getImageAlloc(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVkAlloc QVkTexture::imageAlloc'.
    """
    #  reads the data member QVkAlloc QVkTexture::imageAlloc
    return self.uglySide.call('ritual_get_10QVkTexture10imageAlloc')

  @owns.GET
  def _getOwns(self) -> bool:
    """
    Reads Qt's data member 'bool QVkTexture::owns'.
    """
    #  reads the data member bool QVkTexture::owns
    return self.uglySide.call('ritual_get_10QVkTexture4owns')

  @usageState.GET
  def _getUsageState(self) -> UsageState:
    """
    Reads Qt's data member 'QVkTexture::UsageState QVkTexture::usageState' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVkTexture. It keeps this object alive while it
    is held.
    """
    #  reads the data member UsageState QVkTexture::usageState
    address = self.uglySide.call('ritual_get_10QVkTexture10usageState')
    return QVkTexture.UsageState._cuteInside(address, self)

  @mipLevelCount.GET
  def _getMipLevelCount(self) -> int:
    """
    Reads Qt's data member 'uint QVkTexture::mipLevelCount'.
    """
    #  reads the data member uint QVkTexture::mipLevelCount
    return self.uglySide.call('ritual_get_10QVkTexture13mipLevelCount')

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QVkTexture::lastActiveFrameSlot'.
    """
    #  reads the data member int QVkTexture::lastActiveFrameSlot
    return self.uglySide.call('ritual_get_10QVkTexture19lastActiveFrameSlot')

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkTexture::generation'.
    """
    #  reads the data member uint QVkTexture::generation
    return self.uglySide.call('ritual_get_10QVkTexture10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @owns.SET
  def _setOwns(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVkTexture::owns'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('owns', value, bool)
    #  writes the data member bool QVkTexture::owns
    self.uglySide.call('ritual_set_10QVkTexture4owns', value)

  @usageState.SET
  def _setUsageState(self, value: UsageState) -> None:
    """
    Writes Qt's data member 'QVkTexture::UsageState QVkTexture::usageState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVkTexture.UsageState):
      raise TypeException('usageState', value, QVkTexture.UsageState)
    #  writes the data member UsageState QVkTexture::usageState
    self.uglySide.call(
        'ritual_set_10QVkTexture10usageState', self._valueOf(value),
    )

  @mipLevelCount.SET
  def _setMipLevelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkTexture::mipLevelCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipLevelCount', value, int)
    #  writes the data member uint QVkTexture::mipLevelCount
    self.uglySide.call('ritual_set_10QVkTexture13mipLevelCount', value)

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkTexture::lastActiveFrameSlot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QVkTexture::lastActiveFrameSlot
    self.uglySide.call('ritual_set_10QVkTexture19lastActiveFrameSlot', value)

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkTexture::generation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QVkTexture::generation
    self.uglySide.call('ritual_set_10QVkTexture10generation', value)

  @overload(int)
  def setNativeLayout(self, layout: int) -> None:
    """
    Calls Qt's 'void QVkTexture::setNativeLayout(int layout)'.

    Qt's own words: https://doc.qt.io/qt-6/qvktexture.html#setNativeLayout

    Parameters
    ----------

    layout : int
      Passed on as it is.
    """
    #  void QVkTexture::setNativeLayout(int layout)
    ritual = 'ritual_ZN10QVkTexture15setNativeLayoutEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QVkTexture15setNativeLayoutEi'
    self.uglySide.call(ritual, layout)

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
    Qt's 'QVkTexture::QVkTexture(QRhiImplementation *rhi, Format format,
    const QSize &pixelSize, int depth, int arraySize, int sampleCount, Flags
    flags)': leans on 'QVkTexture::create()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QVkTexture.__init__' has no cute function yet. Qt's "
        "'QVkTexture::QVkTexture(QRhiImplementation *rhi, Format format, "
        "const QSize &pixelSize, int depth, int arraySize, int sampleCount, "
        "Flags flags)': leans on 'QVkTexture::create()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
    Calls Qt's 'void QVkTexture::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvktexture.html#destroy
    """
    #  void QVkTexture::destroy()
    ritual = 'ritual_ZN10QVkTexture7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QVkTexture7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVkTexture::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qvktexture.html#create
    """
    #  bool QVkTexture::create()
    return self.uglySide.call('ritual_ZN10QVkTexture6createEv')

  @overload(QRhiTexture.NativeTexture)
  def createFrom(self, src: QRhiTexture.NativeTexture) -> bool:
    """
    Calls Qt's 'bool QVkTexture::createFrom(NativeTexture src)'.

    Qt's own words: https://doc.qt.io/qt-6/qvktexture.html#createFrom

    Parameters
    ----------

    src : QRhiTexture.NativeTexture
      Passed on as a value: Qt reads the C++ QRhiTexture::NativeTexture,
      which stays Python's own.
    """
    #  bool QVkTexture::createFrom(NativeTexture src)
    return self.uglySide.call(
        'ritual_ZN10QVkTexture10createFromEN11QRhiTexture13NativeTextureE',
        self._valueOf(src),
    )

  def nativeTexture(self) -> QRhiTexture.NativeTexture:
    """
    Calls Qt's 'NativeTexture QVkTexture::nativeTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/qvktexture.html#nativeTexture

    Returns
    -------

    QRhiTexture.NativeTexture
      A new cute QRhiTexture::NativeTexture around the copy Qt gave back.
      Python owns it.
    """
    #  NativeTexture QVkTexture::nativeTexture()
    ritual = 'ritual_ZN10QVkTexture13nativeTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QVkTexture13nativeTextureEv'
    address = self.uglySide.call(ritual)
    return QRhiTexture.NativeTexture._cuteOwning(address)

  @staticmethod
  def finishCreate(*__, **_) -> Never:
    """
    Qt's 'bool QVkTexture::finishCreate()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: member
    access into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QVkTexture.finishCreate' has no cute function yet. Qt's 'bool "
        "QVkTexture::finishCreate()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def perLevelImageViewForLoadStore(*__, **_) -> Never:
    """
    Qt's 'VkImageView QVkTexture::perLevelImageViewForLoadStore(int level)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QVkTexture.perLevelImageViewForLoadStore' has no cute function "
        "yet. Qt's 'VkImageView "
        "QVkTexture::perLevelImageViewForLoadStore(int level)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def prepareCreate(*__, **_) -> Never:
    """
    Qt's 'bool QVkTexture::prepareCreate(QSize *adjustedSize)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'QVulkanFunctions'.
    """
    raise NotImplementedError(
        "'QVkTexture.prepareCreate' has no cute function yet. Qt's 'bool "
        "QVkTexture::prepareCreate(QSize *adjustedSize)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type "
        "'QVulkanFunctions'.")
