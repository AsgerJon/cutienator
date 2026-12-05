"""
QRasterPaintEngineState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QRasterPaintEngineState to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QPainterState

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRasterPaintEngineState(QPainterState):
  """
  The cute side of Qt's QRasterPaintEngineState: a plain Python object
  standing in front of one C++ QRasterPaintEngineState.

  It is built on the cute 'QPainterState', as Qt's QRasterPaintEngineState is
  built on Qt's QPainterState, and has everything that class has.

  C++ hands a QRasterPaintEngineState around as a copy, so every C++
  QRasterPaintEngineState behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRasterPaintEngineState yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QRasterPaintEngineState that Python can read are attributes, 12 in all:
  'lastPen', 'penData', 'stroker', 'strokeFlags', 'lastBrush', 'brushData',
  'fillFlags', 'pixmapFlags', 'intOpacity', 'txscale', 'clip', 'dirty'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRasterPaintEngineState::~QRasterPaintEngineState()': the
    destructor: Python removes its C++ QRasterPaintEngineState by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QRasterPaintEngineState is created at the first use, not by
    'QRasterPaintEngineState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRasterPaintEngineState back gives a copy the ritual
    made for Python, in a new cute QRasterPaintEngineState.
  """

  #  The classes Qt writes inside QRasterPaintEngineState, each a class in
  #  here as in C++.

  class Flags(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRasterPaintEngineState::Flags: a plain Python
    object standing in front of one C++ QRasterPaintEngineState::Flags.

    C++ hands a QRasterPaintEngineState::Flags around as a copy, so every C++
    QRasterPaintEngineState::Flags behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRasterPaintEngineState::Flags yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRasterPaintEngineState::Flags that Python can read are attributes, 9 in
    all: 'has_clip_ownership', 'fast_pen', 'non_complex_pen', 'antialiased',
    'bilinear', 'fast_text', 'tx_noshear', 'fast_images', 'cosmetic_brush';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRasterPaintEngineState::Flags::~Flags()': the destructor: Python
      removes its C++ QRasterPaintEngineState::Flags by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QRasterPaintEngineState::Flags is created at the first use, not
      by 'QRasterPaintEngineState::Flags(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRasterPaintEngineState::Flags back gives a copy
      the ritual made for Python, in a new cute
      QRasterPaintEngineState::Flags.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRasterPaintEngineState::Flags'

    #  Qt's '~QRasterPaintEngineState::Flags()'. Naming it makes this a value
    #  class: Python owns every C++ QRasterPaintEngineState::Flags behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QRasterPaintEngineState5FlagsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRasterPaintEngineState::Flags, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    has_clip_ownership = Field()
    fast_pen = Field()
    non_complex_pen = Field()
    antialiased = Field()
    bilinear = Field()
    fast_text = Field()
    tx_noshear = Field()
    fast_images = Field()
    cosmetic_brush = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @has_clip_ownership.GET
    def _getHas_clip_ownership(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::has_clip_ownership'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::has_clip_ownership
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags18has_clip_ownership',
      )

    @fast_pen.GET
    def _getFast_pen(self) -> int:
      """
      Reads Qt's data member 'uint QRasterPaintEngineState::Flags::fast_pen'.
      """
      #  reads the data member uint QRasterPaintEngineState::Flags::fast_pen
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags8fast_pen',
      )

    @non_complex_pen.GET
    def _getNon_complex_pen(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::non_complex_pen'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::non_complex_pen
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags15non_complex_pen',
      )

    @antialiased.GET
    def _getAntialiased(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::antialiased'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::antialiased
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags11antialiased',
      )

    @bilinear.GET
    def _getBilinear(self) -> int:
      """
      Reads Qt's data member 'uint QRasterPaintEngineState::Flags::bilinear'.
      """
      #  reads the data member uint QRasterPaintEngineState::Flags::bilinear
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags8bilinear',
      )

    @fast_text.GET
    def _getFast_text(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::fast_text'.
      """
      #  reads the data member uint QRasterPaintEngineState::Flags::fast_text
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags9fast_text',
      )

    @tx_noshear.GET
    def _getTx_noshear(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::tx_noshear'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::tx_noshear
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags10tx_noshear',
      )

    @fast_images.GET
    def _getFast_images(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::fast_images'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::fast_images
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags11fast_images',
      )

    @cosmetic_brush.GET
    def _getCosmetic_brush(self) -> int:
      """
      Reads Qt's data member 'uint
      QRasterPaintEngineState::Flags::cosmetic_brush'.
      """
      #  reads the data member uint
      #      QRasterPaintEngineState::Flags::cosmetic_brush
      return self.uglySide.call(
          'ritual_get_23QRasterPaintEngineState5Flags14cosmetic_brush',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @has_clip_ownership.SET
    def _setHas_clip_ownership(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::has_clip_ownership'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('has_clip_ownership', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::has_clip_ownership
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags18has_clip_ownership',
          value,
      )

    @fast_pen.SET
    def _setFast_pen(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::fast_pen'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fast_pen', value, int)
      #  writes the data member uint QRasterPaintEngineState::Flags::fast_pen
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags8fast_pen', value,
      )

    @non_complex_pen.SET
    def _setNon_complex_pen(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::non_complex_pen'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('non_complex_pen', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::non_complex_pen
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags15non_complex_pen',
          value,
      )

    @antialiased.SET
    def _setAntialiased(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::antialiased'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('antialiased', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::antialiased
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags11antialiased', value,
      )

    @bilinear.SET
    def _setBilinear(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::bilinear'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bilinear', value, int)
      #  writes the data member uint QRasterPaintEngineState::Flags::bilinear
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags8bilinear', value,
      )

    @fast_text.SET
    def _setFast_text(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::fast_text'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fast_text', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::fast_text
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags9fast_text', value,
      )

    @tx_noshear.SET
    def _setTx_noshear(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::tx_noshear'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('tx_noshear', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::tx_noshear
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags10tx_noshear', value,
      )

    @fast_images.SET
    def _setFast_images(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::fast_images'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fast_images', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::fast_images
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags11fast_images', value,
      )

    @cosmetic_brush.SET
    def _setCosmetic_brush(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRasterPaintEngineState::Flags::cosmetic_brush'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cosmetic_brush', value, int)
      #  writes the data member uint
      #      QRasterPaintEngineState::Flags::cosmetic_brush
      self.uglySide.call(
          'ritual_set_23QRasterPaintEngineState5Flags14cosmetic_brush',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Flags:
      """
      Gives a new QRasterPaintEngineState::Flags made by Qt's copy
      constructor: a C++ QRasterPaintEngineState::Flags of its own, which
      Python owns, holding what this one holds.
      """
      return QRasterPaintEngineState.Flags(self)

    def __deepcopy__(self, memo: dict) -> Flags:
      """As '__copy__': C++ copies a QRasterPaintEngineState::Flags whole."""
      return QRasterPaintEngineState.Flags(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRasterPaintEngineState::Flags::Flags()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrasterpaintenginestate-flags.html#Flags
      """
      #  QRasterPaintEngineState::Flags::Flags()
      self._noteCreation(
          QRasterPaintEngineState.Flags, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRasterPaintEngineState5FlagsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRasterPaintEngineState.Flags) -> None:
      """
      Notes what was given, for Qt's
      'QRasterPaintEngineState::Flags::Flags(const
      QRasterPaintEngineState::Flags &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrasterpaintenginestate-flags.html#Flags

      Parameters
      ----------

      other : QRasterPaintEngineState.Flags
        Passed on as a value: Qt reads the C++
        QRasterPaintEngineState::Flags, which stays Python's own.
      """
      #  QRasterPaintEngineState::Flags::Flags(const
      #      QRasterPaintEngineState::Flags &other)
      self._noteCreation(
          QRasterPaintEngineState.Flags, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN23QRasterPaintEngineState5FlagsC1ERKS0_',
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
  __qt_class__ = 'QRasterPaintEngineState'

  #  Qt's '~QRasterPaintEngineState()'. Naming it makes this a value class:
  #  Python owns every C++ QRasterPaintEngineState behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRasterPaintEngineStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRasterPaintEngineState, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lastPen = Field()
  penData = Field()
  stroker = Field()
  strokeFlags = Field()
  lastBrush = Field()
  brushData = Field()
  fillFlags = Field()
  pixmapFlags = Field()
  intOpacity = Field()
  txscale = Field()
  clip = Field()
  dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastPen.GET
  def _getLastPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QRasterPaintEngineState::lastPen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRasterPaintEngineState. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPen QRasterPaintEngineState::lastPen
    address = self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState7lastPen',
    )
    from . import QPen
    return QPen._cuteInside(address, self)

  @penData.GET
  def _getPenData(self) -> QSpanData:
    """
    Reads Qt's data member 'QSpanData QRasterPaintEngineState::penData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRasterPaintEngineState. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSpanData QRasterPaintEngineState::penData
    address = self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState7penData',
    )
    from . import QSpanData
    return QSpanData._cuteInside(address, self)

  @stroker.GET
  def _getStroker(self) -> Optional[QStrokerOps]:
    """
    Reads Qt's data member 'QStrokerOps * QRasterPaintEngineState::stroker'.
    """
    #  reads the data member QStrokerOps * QRasterPaintEngineState::stroker
    address = self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState7stroker',
    )
    from . import QStrokerOps
    return QStrokerOps._cuteAt(address)

  @strokeFlags.GET
  def _getStrokeFlags(self) -> int:
    """
    Reads Qt's data member 'uint QRasterPaintEngineState::strokeFlags'.
    """
    #  reads the data member uint QRasterPaintEngineState::strokeFlags
    return self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState11strokeFlags',
    )

  @lastBrush.GET
  def _getLastBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QRasterPaintEngineState::lastBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRasterPaintEngineState. It keeps this object
    alive while it is held.
    """
    #  reads the data member QBrush QRasterPaintEngineState::lastBrush
    address = self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState9lastBrush',
    )
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @brushData.GET
  def _getBrushData(self) -> QSpanData:
    """
    Reads Qt's data member 'QSpanData QRasterPaintEngineState::brushData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRasterPaintEngineState. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSpanData QRasterPaintEngineState::brushData
    address = self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState9brushData',
    )
    from . import QSpanData
    return QSpanData._cuteInside(address, self)

  @fillFlags.GET
  def _getFillFlags(self) -> int:
    """
    Reads Qt's data member 'uint QRasterPaintEngineState::fillFlags'.
    """
    #  reads the data member uint QRasterPaintEngineState::fillFlags
    return self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState9fillFlags',
    )

  @pixmapFlags.GET
  def _getPixmapFlags(self) -> int:
    """
    Reads Qt's data member 'uint QRasterPaintEngineState::pixmapFlags'.
    """
    #  reads the data member uint QRasterPaintEngineState::pixmapFlags
    return self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState11pixmapFlags',
    )

  @intOpacity.GET
  def _getIntOpacity(self) -> int:
    """
    Reads Qt's data member 'int QRasterPaintEngineState::intOpacity'.
    """
    #  reads the data member int QRasterPaintEngineState::intOpacity
    return self.uglySide.call(
        'ritual_get_23QRasterPaintEngineState10intOpacity',
    )

  @txscale.GET
  def _getTxscale(self) -> float:
    """
    Reads Qt's data member 'qreal QRasterPaintEngineState::txscale'.
    """
    #  reads the data member qreal QRasterPaintEngineState::txscale
    return self.uglySide.call('ritual_get_23QRasterPaintEngineState7txscale')

  @clip.GET
  def _getClip(self) -> Optional[QClipData]:
    """
    Reads Qt's data member 'QClipData * QRasterPaintEngineState::clip'.
    """
    #  reads the data member QClipData * QRasterPaintEngineState::clip
    address = self.uglySide.call('ritual_get_23QRasterPaintEngineState4clip')
    from . import QClipData
    return QClipData._cuteAt(address)

  @dirty.GET
  def _getDirty(self) -> int:
    """
    Reads Qt's data member 'uint QRasterPaintEngineState::dirty'.
    """
    #  reads the data member uint QRasterPaintEngineState::dirty
    return self.uglySide.call('ritual_get_23QRasterPaintEngineState5dirty')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastPen.SET
  def _setLastPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QRasterPaintEngineState::lastPen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPen
    if not isinstance(value, QPen):
      raise TypeException('lastPen', value, QPen)
    #  writes the data member QPen QRasterPaintEngineState::lastPen
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState7lastPen', self._valueOf(value),
    )

  @penData.SET
  def _setPenData(self, value: QSpanData) -> None:
    """
    Writes Qt's data member 'QSpanData QRasterPaintEngineState::penData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSpanData
    if not isinstance(value, QSpanData):
      raise TypeException('penData', value, QSpanData)
    #  writes the data member QSpanData QRasterPaintEngineState::penData
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState7penData', self._valueOf(value),
    )

  @stroker.SET
  def _setStroker(self, value: QStrokerOps) -> None:
    """
    Writes Qt's data member 'QStrokerOps * QRasterPaintEngineState::stroker'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QStrokerOps
    if not isinstance(value, (QStrokerOps, NoneType)):
      raise TypeException('stroker', value, QStrokerOps, NoneType)
    #  writes the data member QStrokerOps * QRasterPaintEngineState::stroker
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState7stroker',
        self._addressOf(value),
    )

  @strokeFlags.SET
  def _setStrokeFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRasterPaintEngineState::strokeFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strokeFlags', value, int)
    #  writes the data member uint QRasterPaintEngineState::strokeFlags
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState11strokeFlags', value,
    )

  @lastBrush.SET
  def _setLastBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QRasterPaintEngineState::lastBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('lastBrush', value, QBrush)
    #  writes the data member QBrush QRasterPaintEngineState::lastBrush
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState9lastBrush',
        self._valueOf(value),
    )

  @brushData.SET
  def _setBrushData(self, value: QSpanData) -> None:
    """
    Writes Qt's data member 'QSpanData QRasterPaintEngineState::brushData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSpanData
    if not isinstance(value, QSpanData):
      raise TypeException('brushData', value, QSpanData)
    #  writes the data member QSpanData QRasterPaintEngineState::brushData
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState9brushData',
        self._valueOf(value),
    )

  @fillFlags.SET
  def _setFillFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRasterPaintEngineState::fillFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fillFlags', value, int)
    #  writes the data member uint QRasterPaintEngineState::fillFlags
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState9fillFlags', value,
    )

  @pixmapFlags.SET
  def _setPixmapFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRasterPaintEngineState::pixmapFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pixmapFlags', value, int)
    #  writes the data member uint QRasterPaintEngineState::pixmapFlags
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState11pixmapFlags', value,
    )

  @intOpacity.SET
  def _setIntOpacity(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRasterPaintEngineState::intOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('intOpacity', value, int)
    #  writes the data member int QRasterPaintEngineState::intOpacity
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState10intOpacity', value,
    )

  @txscale.SET
  def _setTxscale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRasterPaintEngineState::txscale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('txscale', value, int, float)
    #  writes the data member qreal QRasterPaintEngineState::txscale
    self.uglySide.call('ritual_set_23QRasterPaintEngineState7txscale', value)

  @clip.SET
  def _setClip(self, value: QClipData) -> None:
    """
    Writes Qt's data member 'QClipData * QRasterPaintEngineState::clip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QClipData
    if not isinstance(value, (QClipData, NoneType)):
      raise TypeException('clip', value, QClipData, NoneType)
    #  writes the data member QClipData * QRasterPaintEngineState::clip
    self.uglySide.call(
        'ritual_set_23QRasterPaintEngineState4clip', self._addressOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRasterPaintEngineState::dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirty', value, int)
    #  writes the data member uint QRasterPaintEngineState::dirty
    self.uglySide.call('ritual_set_23QRasterPaintEngineState5dirty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRasterPaintEngineState:
    """
    Gives a new QRasterPaintEngineState made by Qt's copy constructor: a C++
    QRasterPaintEngineState of its own, which Python owns, holding what this
    one holds.
    """
    return QRasterPaintEngineState(self)

  def __deepcopy__(self, memo: dict) -> QRasterPaintEngineState:
    """As '__copy__': C++ copies a QRasterPaintEngineState whole."""
    return QRasterPaintEngineState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QRasterPaintEngineState) -> None:
    """
    Notes what was given, for Qt's
    'QRasterPaintEngineState::QRasterPaintEngineState(const
    QRasterPaintEngineState &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintenginestate.html

    Parameters
    ----------

    other : QRasterPaintEngineState
      Passed on as a value: Qt reads the C++ QRasterPaintEngineState, which
      stays Python's own.
    """
    #  QRasterPaintEngineState::QRasterPaintEngineState(const
    #      QRasterPaintEngineState &other)
    self._noteCreation(QRasterPaintEngineState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRasterPaintEngineStateC1ERKS_',
        self._valueOf(other),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRasterPaintEngineState::QRasterPaintEngineState()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintenginestate.html
    """
    #  QRasterPaintEngineState::QRasterPaintEngineState()
    self._noteCreation(QRasterPaintEngineState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRasterPaintEngineStateC1Ev',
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
