"""
Qt3DRender::Render::WaitFence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/waitfence_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::WaitFence to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class WaitFence(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::WaitFence: a plain Python object
  standing in front of one C++ Qt3DRender::Render::WaitFence.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::WaitFence is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::WaitFence that has a ritual and
  that Python can call so far, 2 names in all: 'data', 'syncFromFrontEnd'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::WaitFence that Python can read are attributes, 1 in
  all: 'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::WaitFence::~WaitFence()': the destructor:
    Python never removes a C++ Qt3DRender::Render::WaitFence.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::WaitFence is created at the first use, not by
    'Qt3DRender::Render::WaitFence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::WaitFence.
  """

  #  The classes Qt writes inside Qt3DRender::Render::WaitFence, each a class
  #  in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::WaitFence::Data: a plain Python
    object standing in front of one C++ Qt3DRender::Render::WaitFence::Data.

    C++ hands a Qt3DRender::Render::WaitFence::Data around as a copy, so
    every C++ Qt3DRender::Render::WaitFence::Data behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::WaitFence::Data yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DRender::Render::WaitFence::Data that Python can read are attributes,
    4 in all: 'handleType', 'handle', 'waitOnCPU', 'timeout'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::WaitFence::Data::~Data()': the destructor:
      Python removes its C++ Qt3DRender::Render::WaitFence::Data by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::WaitFence::Data is created at the first
      use, not by 'Qt3DRender::Render::WaitFence::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::WaitFence::Data back gives a
      copy the ritual made for Python, in a new cute
      Qt3DRender::Render::WaitFence::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::WaitFence::Data'

    #  Qt's '~Qt3DRender::Render::WaitFence::Data()'. Naming it makes this a
    #  value class: Python owns every C++ Qt3DRender::Render::WaitFence::Data
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render9WaitFence4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Render::WaitFence::Data, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    handleType = Field()
    handle = Field()
    waitOnCPU = Field()
    timeout = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handleType.GET
    def _getHandleType(self) -> Qt3DRender.QWaitFence.HandleType:
      """
      Reads Qt's data member 'Qt3DRender::QWaitFence::HandleType
      Qt3DRender::Render::WaitFence::Data::handleType'.
      """
      #  reads the data member QWaitFence::HandleType
      #      Qt3DRender::Render::WaitFence::Data::handleType
      return Qt3DRender.QWaitFence.HandleType(self.uglySide.call(
          'ritual_get_10Qt3DRender6Render9WaitFence4Data10handleType',
      ))

    @handle.GET
    def _getHandle(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      Qt3DRender::Render::WaitFence::Data::handle' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::Render::WaitFence::Data. It keeps this object alive while
      it is held.
      """
      #  reads the data member QVariant
      #      Qt3DRender::Render::WaitFence::Data::handle
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render9WaitFence4Data6handle',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @waitOnCPU.GET
    def _getWaitOnCPU(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::Render::WaitFence::Data::waitOnCPU'.
      """
      #  reads the data member bool
      #      Qt3DRender::Render::WaitFence::Data::waitOnCPU
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render9WaitFence4Data9waitOnCPU',
      )

    @timeout.GET
    def _getTimeout(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DRender::Render::WaitFence::Data::timeout'.
      """
      #  reads the data member quint64
      #      Qt3DRender::Render::WaitFence::Data::timeout
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render9WaitFence4Data7timeout',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @handleType.SET
    def _setHandleType(
        self,
        value: Qt3DRender.QWaitFence.HandleType,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::QWaitFence::HandleType
      Qt3DRender::Render::WaitFence::Data::handleType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.QWaitFence.HandleType):
        raise TypeException(
            'handleType', value, Qt3DRender.QWaitFence.HandleType)
      #  writes the data member QWaitFence::HandleType
      #      Qt3DRender::Render::WaitFence::Data::handleType
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render9WaitFence4Data10handleType',
          value.value,
      )

    @handle.SET
    def _setHandle(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      Qt3DRender::Render::WaitFence::Data::handle'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('handle', value, QVariant)
      #  writes the data member QVariant
      #      Qt3DRender::Render::WaitFence::Data::handle
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render9WaitFence4Data6handle',
          self._valueOf(value),
      )

    @waitOnCPU.SET
    def _setWaitOnCPU(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::Render::WaitFence::Data::waitOnCPU'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('waitOnCPU', value, bool)
      #  writes the data member bool
      #      Qt3DRender::Render::WaitFence::Data::waitOnCPU
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render9WaitFence4Data9waitOnCPU', value,
      )

    @timeout.SET
    def _setTimeout(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DRender::Render::WaitFence::Data::timeout'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timeout', value, int)
      #  writes the data member quint64
      #      Qt3DRender::Render::WaitFence::Data::timeout
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render9WaitFence4Data7timeout', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new Qt3DRender::Render::WaitFence::Data made by Qt's copy
      constructor: a C++ Qt3DRender::Render::WaitFence::Data of its own,
      which Python owns, holding what this one holds.
      """
      return WaitFence.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a Qt3DRender::Render::WaitFence::Data whole."""
      return WaitFence.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::WaitFence::Data::Data()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-waitfence-data.html#Data
      """
      #  Qt3DRender::Render::WaitFence::Data::Data()
      self._noteCreation(WaitFence.Data, lambda: Rituals.callFrom(
          'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9WaitFence4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: WaitFence.Data) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::WaitFence::Data::Data(const
      Qt3DRender::Render::WaitFence::Data &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-waitfence-data.html#Data

      Parameters
      ----------

      other : WaitFence.Data
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::WaitFence::Data, which stays Python's own.
      """
      #  Qt3DRender::Render::WaitFence::Data::Data(const
      #      Qt3DRender::Render::WaitFence::Data &other)
      self._noteCreation(WaitFence.Data, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render9WaitFence4DataC1ERKS2_',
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
  __qt_class__ = 'Qt3DRender::Render::WaitFence'

  #  A C++ Qt3DRender::Render::WaitFence Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_WaitFence'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::WaitFence, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> Data:
    """
    Reads Qt's data member 'Qt3DRender::Render::WaitFence::Data
    Qt3DRender::Render::WaitFence::m_data' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DRender::Render::WaitFence. It keeps this object alive while it is
    held.
    """
    #  reads the data member Data Qt3DRender::Render::WaitFence::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9WaitFence6m_data',
    )
    return Qt3DRender.Render.WaitFence.Data._cuteInside(address, self)

  def data(self) -> Data:
    """
    Calls Qt's 'Data Qt3DRender::Render::WaitFence::data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-waitfence.html#data

    Returns
    -------

    Data
      A new cute Qt3DRender::Render::WaitFence::Data around the copy Qt gave
      back. Python owns it.
    """
    #  Data Qt3DRender::Render::WaitFence::data() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9WaitFence4dataEv',
    )
    return Qt3DRender.Render.WaitFence.Data._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: Data) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::WaitFence::Data
    Qt3DRender::Render::WaitFence::m_data'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.WaitFence.Data):
      raise TypeException('m_data', value, Qt3DRender.Render.WaitFence.Data)
    #  writes the data member Data Qt3DRender::Render::WaitFence::m_data
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9WaitFence6m_data',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::WaitFence::WaitFence()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-waitfence.html#WaitFence
    """
    #  Qt3DRender::Render::WaitFence::WaitFence()
    self._noteCreation(WaitFence, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9WaitFenceC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::WaitFence::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-waitfence.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::WaitFence::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9WaitFence16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9WaitFence16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
