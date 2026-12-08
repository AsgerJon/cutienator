"""
QWidgetPaintContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QWidgetPaintContext to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
  from ..QtGui import QPaintDevice, QPainter, QRegion
  from . import QWidgetRepaintManager
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintDevice = WAIT['QPaintDevice']
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']
  QRegion = WAIT['QRegion']
  QWidgetRepaintManager = WAIT['QWidgetRepaintManager']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetPaintContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWidgetPaintContext: a plain Python object standing
  in front of one C++ QWidgetPaintContext.

  C++ hands a QWidgetPaintContext around as a copy, so every C++
  QWidgetPaintContext behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QWidgetPaintContext yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QWidgetPaintContext that
  Python can read are attributes, 7 in all: 'pdev', 'rgn', 'offset', 'flags',
  'sharedPainter', 'repaintManager', 'painter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWidgetPaintContext::~QWidgetPaintContext()': the destructor:
    Python removes its C++ QWidgetPaintContext by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QWidgetPaintContext is created at the first use, not by
    'QWidgetPaintContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWidgetPaintContext back gives a copy the ritual made
    for Python, in a new cute QWidgetPaintContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetPaintContext'

  #  Qt's '~QWidgetPaintContext()'. Naming it makes this a value class:
  #  Python owns every C++ QWidgetPaintContext behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QWidgetPaintContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetPaintContext, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pdev = Field()
  rgn = Field()
  offset = Field()
  flags = Field()
  sharedPainter = Field()
  repaintManager = Field()
  painter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pdev.GET
  def _getPdev(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice * QWidgetPaintContext::pdev'.
    """
    #  reads the data member QPaintDevice * QWidgetPaintContext::pdev
    address = self.uglySide.call('ritual_get_19QWidgetPaintContext4pdev')
    from ..QtGui import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @rgn.GET
  def _getRgn(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWidgetPaintContext::rgn' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWidgetPaintContext. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegion QWidgetPaintContext::rgn
    address = self.uglySide.call('ritual_get_19QWidgetPaintContext3rgn')
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @offset.GET
  def _getOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QWidgetPaintContext::offset' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWidgetPaintContext. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QWidgetPaintContext::offset
    address = self.uglySide.call('ritual_get_19QWidgetPaintContext6offset')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> QWidgetPrivate.DrawWidgetFlags:
    """
    Reads Qt's data member 'QWidgetPrivate::DrawWidgetFlags
    QWidgetPaintContext::flags'.
    """
    #  reads the data member QWidgetPrivate::DrawWidgetFlags
    #      QWidgetPaintContext::flags
    return QWidgetPrivate.DrawWidgetFlags(self.uglySide.call(
        'ritual_get_19QWidgetPaintContext5flags',
    ))

  @sharedPainter.GET
  def _getSharedPainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QWidgetPaintContext::sharedPainter'.
    """
    #  reads the data member QPainter * QWidgetPaintContext::sharedPainter
    address = self.uglySide.call(
        'ritual_get_19QWidgetPaintContext13sharedPainter',
    )
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  @repaintManager.GET
  def _getRepaintManager(self) -> Optional[QWidgetRepaintManager]:
    """
    Reads Qt's data member 'QWidgetRepaintManager *
    QWidgetPaintContext::repaintManager'.
    """
    #  reads the data member QWidgetRepaintManager *
    #      QWidgetPaintContext::repaintManager
    address = self.uglySide.call(
        'ritual_get_19QWidgetPaintContext14repaintManager',
    )
    from . import QWidgetRepaintManager
    return QWidgetRepaintManager._cuteAt(address)

  @painter.GET
  def _getPainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QWidgetPaintContext::painter'.
    """
    #  reads the data member QPainter * QWidgetPaintContext::painter
    address = self.uglySide.call('ritual_get_19QWidgetPaintContext7painter')
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pdev.SET
  def _setPdev(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice * QWidgetPaintContext::pdev'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('pdev', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice * QWidgetPaintContext::pdev
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext4pdev',
        self._addressOf(value, 'QPaintDevice'),
    )

  @rgn.SET
  def _setRgn(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWidgetPaintContext::rgn'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('rgn', value, QRegion)
    #  writes the data member QRegion QWidgetPaintContext::rgn
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext3rgn', self._valueOf(value),
    )

  @offset.SET
  def _setOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QWidgetPaintContext::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('offset', value, QPoint)
    #  writes the data member QPoint QWidgetPaintContext::offset
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext6offset', self._valueOf(value),
    )

  @flags.SET
  def _setFlags(self, value: QWidgetPrivate.DrawWidgetFlags) -> None:
    """
    Writes Qt's data member 'QWidgetPrivate::DrawWidgetFlags
    QWidgetPaintContext::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWidgetPrivate.DrawWidgetFlags):
      raise TypeException('flags', value, QWidgetPrivate.DrawWidgetFlags)
    #  writes the data member QWidgetPrivate::DrawWidgetFlags
    #      QWidgetPaintContext::flags
    self.uglySide.call('ritual_set_19QWidgetPaintContext5flags', value.value)

  @sharedPainter.SET
  def _setSharedPainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QWidgetPaintContext::sharedPainter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('sharedPainter', value, QPainter, NoneType)
    #  writes the data member QPainter * QWidgetPaintContext::sharedPainter
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext13sharedPainter',
        self._addressOf(value),
    )

  @repaintManager.SET
  def _setRepaintManager(self, value: QWidgetRepaintManager) -> None:
    """
    Writes Qt's data member 'QWidgetRepaintManager *
    QWidgetPaintContext::repaintManager'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWidgetRepaintManager
    if not isinstance(value, (QWidgetRepaintManager, NoneType)):
      raise TypeException(
          'repaintManager', value, QWidgetRepaintManager, NoneType)
    #  writes the data member QWidgetRepaintManager *
    #      QWidgetPaintContext::repaintManager
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext14repaintManager',
        self._addressOf(value),
    )

  @painter.SET
  def _setPainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QWidgetPaintContext::painter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QWidgetPaintContext::painter
    self.uglySide.call(
        'ritual_set_19QWidgetPaintContext7painter', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWidgetPaintContext:
    """
    Gives a new QWidgetPaintContext made by Qt's copy constructor: a C++
    QWidgetPaintContext of its own, which Python owns, holding what this one
    holds.
    """
    return QWidgetPaintContext(self)

  def __deepcopy__(self, memo: dict) -> QWidgetPaintContext:
    """As '__copy__': C++ copies a QWidgetPaintContext whole."""
    return QWidgetPaintContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QPaintDevice, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags,
      QPainter, QWidgetRepaintManager,
  )
  @overload(
      QPaintDevice, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags,
      QPainter, NoneType,
  )
  @overload(
      QPaintDevice, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags,
      NoneType, QWidgetRepaintManager,
  )
  @overload(
      QPaintDevice, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags,
      NoneType, NoneType,
  )
  @overload(
      NoneType, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags, QPainter,
      QWidgetRepaintManager,
  )
  @overload(
      NoneType, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags, QPainter,
      NoneType,
  )
  @overload(
      NoneType, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags, NoneType,
      QWidgetRepaintManager,
  )
  @overload(
      NoneType, QRegion, QPoint, QWidgetPrivate.DrawWidgetFlags, NoneType,
      NoneType,
  )
  def __init__(
      self,
      d: Optional[QPaintDevice],
      r: QRegion,
      o: QPoint,
      f: QWidgetPrivate.DrawWidgetFlags,
      p: Optional[QPainter],
      rpm: Optional[QWidgetRepaintManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWidgetPaintContext::QWidgetPaintContext(QPaintDevice *d, const QRegion
    &r, const QPoint &o, QWidgetPrivate::DrawWidgetFlags f, QPainter *p,
    QWidgetRepaintManager *rpm)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetpaintcontext.html#QWidgetPaintContext

    Parameters
    ----------

    d : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    r : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    o : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    f : QWidgetPrivate.DrawWidgetFlags
      Passed on as its number.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rpm : Optional[QWidgetRepaintManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWidgetPaintContext::QWidgetPaintContext(QPaintDevice *d, const
    #      QRegion &r, const QPoint &o, QWidgetPrivate::DrawWidgetFlags f,
    #      QPainter *p, QWidgetRepaintManager *rpm)
    self._noteCreation(QWidgetPaintContext, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN19QWidgetPaintContextC1EP12QPaintDeviceRK7QRegionRK6QPoin'
        't6QFlagsIN14QWidgetPrivate14DrawWidgetFlagEEP8QPainterP21QWidgetRe'
        'paintManager',
        self._addressOf(d, 'QPaintDevice'), self._valueOf(r),
        self._valueOf(o), f.value, self._addressOf(p), self._addressOf(rpm),
    ))

  @overload(THIS)
  def __init__(self, other: QWidgetPaintContext) -> None:
    """
    Notes what was given, for Qt's
    'QWidgetPaintContext::QWidgetPaintContext(const QWidgetPaintContext
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetpaintcontext.html#QWidgetPaintContext

    Parameters
    ----------

    other : QWidgetPaintContext
      Passed on as a value: Qt reads the C++ QWidgetPaintContext, which stays
      Python's own.
    """
    #  QWidgetPaintContext::QWidgetPaintContext(const QWidgetPaintContext
    #      &other)
    self._noteCreation(QWidgetPaintContext, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QWidgetPaintContextC1ERKS_',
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
