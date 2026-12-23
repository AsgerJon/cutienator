"""
QStylePainter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstylepainter.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', written by hand on 2026-12-12 (again on 2026-12-15), and
#  '__init__', '__doc__', '__delete_ritual__', written by hand on 2026-12-15,
#  and 'drawItemText', '_needStyle', 'drawPrimitive', 'drawControl',
#  'drawComplexControl', 'drawItemPixmap', '__init__', 'begin', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QPainter, QPalette
from . import QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from ..QtGui import QPaintDevice, QPixmap
  from . import QStyleOption, QStyleOptionComplex, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintDevice = WAIT['QPaintDevice']
  QPixmap = WAIT['QPixmap']
  QRect = WAIT['QRect']
  QStyleOption = WAIT['QStyleOption']
  QStyleOptionComplex = WAIT['QStyleOptionComplex']
  QWidget = WAIT['QWidget']


class QStylePainter(QPainter):
  """
  The cute side of Qt's QStylePainter: a plain Python object standing in
  front of one C++ QStylePainter.

  It is built on the cute 'QPainter', as Qt's QStylePainter is built on Qt's
  QPainter, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStylePainter that has a ritual and that Python can
  call so far, 7 names in all: 'begin', 'drawPrimitive', 'drawControl',
  'drawComplexControl', 'drawItemText', 'drawItemPixmap', 'style'. It can be
  made from Python, in 3 ways; see '__init__'.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QStylePainter is created at the first use, not by
    'QStylePainter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is refused for the device to paint on and for the widget whose style
    it takes: Qt reads both without looking, which ends the program.
  - Python removes the C++ QStylePainter a program made when its cute object
    goes, which ends it; see QPainter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStylePainter'

  #  Qt's '~QStylePainter()', which its header leaves to the compiler, by a
  #  ritual written by hand. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QStylePainter behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_cute_style_painter_delete'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _needStyle(self) -> bool:
    """
    Refuses to draw where this painter has no style, or paints on nothing:
    Qt reads both without a look. It has the style of the widget it is made
    or begun with; one begun as a QPainter is, with what it paints on alone,
    has none. By hand on 2026-12-23 (the ledger's P247).

    Returns
    -------

    bool
      Whether there is anything to draw on: False where that has no room, as
      a QPixmap of no size; see 'QPainter._noteDevice'.

    Raises
    ------

    RuntimeError
      It has none, or paints on nothing.
    """
    if self._lookBeforeHanding() is not None:
      return False
    if self.uglySide.call('ritual_ZNK13QStylePainter5styleEv') is None:
      infoSpec = """This %s has no style to draw with: make it on a widget,
      or on what it paints on and a widget, or call its 'begin' so."""
      raise RuntimeError(' '.join((infoSpec % type(self).__name__).split()))
    return True

  def style(self) -> Optional[QStyle]:
    """
    Calls Qt's 'QStyle *QStylePainter::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#style

    Returns
    -------

    Optional[QStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyle *QStylePainter::style() const
    address = self.uglySide.call('ritual_ZNK13QStylePainter5styleEv')
    return QStyle._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QStylePainter::QStylePainter()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#QStylePainter
    """
    #  QStylePainter::QStylePainter()
    self._noteCreation(QStylePainter, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePainterC1Ev',
    ))

  @overload(QWidget)
  def __init__(self, w: QWidget) -> None:
    """
    Notes what was given, for Qt's 'QStylePainter::QStylePainter(QWidget
    *w)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#QStylePainter

    Parameters
    ----------

    w : QWidget
      Passed on as the address of its C++ object, which Qt borrows until
      'end': the painter holds it.
    """
    #  QStylePainter::QStylePainter(QWidget *w)
    self._noteCreation(QStylePainter, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePainterC1EP7QWidget',
        self._madeOnAddress(w),
    ))

  @overload(QPaintDevice, QWidget)
  def __init__(self, pd: QPaintDevice, w: QWidget) -> None:
    """
    Notes what was given, for Qt's 'QStylePainter::QStylePainter(QPaintDevice
    *pd, QWidget *w)' at once, as C++ does.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#QStylePainter

    Parameters
    ----------

    pd : QPaintDevice
      Passed on as the address of its C++ object, which Qt borrows until
      'end': it stays Python's own, and the painter holds it.

    w : QWidget
      Passed on as the address of its C++ object, which Qt borrows until
      'end': the painter holds it.
    """
    #  QStylePainter::QStylePainter(QPaintDevice *pd, QWidget *w)
    pd = self._deviceOf(pd)
    self._noteCreation(QStylePainter, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QStylePainterC1EP12QPaintDeviceP7QWidget',
        self._addressOf(pd, 'QPaintDevice'), self._madeOnAddress(w),
    ))
    self._getUglySide()
    self._noteDevice(pd)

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

  @overload(QWidget)
  def begin(self, w: QWidget) -> bool:
    """
    Calls Qt's 'bool QStylePainter::begin(QWidget *w)'.

    Written by hand on 2026-12-12: Qt paints on the widget until 'end',
    and keeps it no longer, so the painter holds it until then
    ('_lentAddressOf'), or for as long as the painter lives, as
    'QPainter.begin' holds its device; it was handed on as Qt's to keep.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#begin

    Parameters
    ----------

    w : QWidget
      Passed on as the address of its C++ object, which Qt borrows until
      'end', the painter holding it until then.
    """
    #  bool QStylePainter::begin(QWidget *w)
    return self.uglySide.call(
        'ritual_ZN13QStylePainter5beginEP7QWidget',
        self._lentAddressOf(w, None, self),
    )

  @overload(QPaintDevice, QWidget)
  def begin(self, pd: QPaintDevice, w: QWidget) -> bool:
    """
    Calls Qt's 'bool QStylePainter::begin(QPaintDevice *pd, QWidget *w)'.

    Written by hand on 2026-12-12: Qt paints on the device, in the style
    of the widget, until 'end', and keeps neither longer, so the device
    stays Python's own, and the painter holds both until then
    ('_lentAddressOf'), or for as long as the painter lives, as
    'QPainter.begin' holds its device; they were handed on as Qt's to keep.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#begin

    Parameters
    ----------

    pd : QPaintDevice
      Passed on as the address of its C++ object, which Qt borrows until
      'end': it stays Python's own, and the painter holds it until then.

    w : QWidget
      Passed on as the address of its C++ object, which Qt borrows until
      'end', the painter holding it until then.
    """
    #  bool QStylePainter::begin(QPaintDevice *pd, QWidget *w)
    pd = self._deviceOf(pd)
    began = self.uglySide.call(
        'ritual_ZN13QStylePainter5beginEP12QPaintDeviceP7QWidget',
        self._lentAddressOf(pd, 'QPaintDevice', self),
        self._lentAddressOf(w, None, self),
    )
    self._noteDevice(pd)
    return began

  @overload(QStyle.PrimitiveElement, QStyleOption)
  def drawPrimitive(
      self,
      pe: QStyle.PrimitiveElement,
      opt: QStyleOption,
  ) -> None:
    """
    Calls Qt's 'void QStylePainter::drawPrimitive(QStyle::PrimitiveElement
    pe, const QStyleOption &opt)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#drawPrimitive

    Parameters
    ----------

    pe : QStyle.PrimitiveElement
      Passed on as its number.

    opt : QStyleOption
      Passed on as a value: Qt reads the C++ QStyleOption, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      It has no style, or paints on nothing.
    """
    #  void QStylePainter::drawPrimitive(QStyle::PrimitiveElement pe, const
    #      QStyleOption &opt)
    if not self._needStyle():
      return
    self.uglySide.call(
        'ritual_ZN13QStylePainter13drawPrimitiveEN6QStyle16PrimitiveElement'
        'ERK12QStyleOption',
        pe.value, self._valueOf(opt),
    )

  @overload(QStyle.ControlElement, QStyleOption)
  def drawControl(
      self,
      ce: QStyle.ControlElement,
      opt: QStyleOption,
  ) -> None:
    """
    Calls Qt's 'void QStylePainter::drawControl(QStyle::ControlElement ce,
    const QStyleOption &opt)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#drawControl

    Parameters
    ----------

    ce : QStyle.ControlElement
      Passed on as its number.

    opt : QStyleOption
      Passed on as a value: Qt reads the C++ QStyleOption, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      It has no style, or paints on nothing.
    """
    #  void QStylePainter::drawControl(QStyle::ControlElement ce, const
    #      QStyleOption &opt)
    if not self._needStyle():
      return
    self.uglySide.call(
        'ritual_ZN13QStylePainter11drawControlEN6QStyle14ControlElementERK1'
        '2QStyleOption',
        ce.value, self._valueOf(opt),
    )

  @overload(QStyle.ComplexControl, QStyleOptionComplex)
  def drawComplexControl(
      self,
      cc: QStyle.ComplexControl,
      opt: QStyleOptionComplex,
  ) -> None:
    """
    Calls Qt's 'void QStylePainter::drawComplexControl(QStyle::ComplexControl
    cc, const QStyleOptionComplex &opt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylepainter.html#drawComplexControl

    Parameters
    ----------

    cc : QStyle.ComplexControl
      Passed on as its number.

    opt : QStyleOptionComplex
      Passed on as a value: Qt reads the C++ QStyleOptionComplex, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      It has no style, or paints on nothing.
    """
    #  void QStylePainter::drawComplexControl(QStyle::ComplexControl cc,
    #      const QStyleOptionComplex &opt)
    if not self._needStyle():
      return
    self.uglySide.call(
        'ritual_ZN13QStylePainter18drawComplexControlEN6QStyle14ComplexCont'
        'rolERK19QStyleOptionComplex',
        cc.value, self._valueOf(opt),
    )

  @overload(QRect, int, QPalette, bool, str)
  @overload(QRect, int, QPalette, bool, str, QPalette.ColorRole)
  def drawItemText(
      self,
      r: QRect,
      flags: int,
      pal: QPalette,
      enabled: bool,
      text: str,
      textRole: QPalette.ColorRole = QPalette.ColorRole.NoRole,
  ) -> None:
    """
    Calls Qt's 'void QStylePainter::drawItemText(const QRect &r, int flags,
    const QPalette &pal, bool enabled, const QString &text,
    QPalette::ColorRole textRole)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#drawItemText

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    flags : int
      Passed on as it is.

    pal : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.

    enabled : bool
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.

    textRole : QPalette.ColorRole
      Passed on as its number. May be left out, as in Qt: it is then
      QPalette.ColorRole.NoRole.

    Raises
    ------

    ValueError
      'textRole' is 'NColorRoles', which says how many there are.

    RuntimeError
      It has no style, or paints on nothing.
    """
    #  void QStylePainter::drawItemText(const QRect &r, int flags, const
    #      QPalette &pal, bool enabled, const QString &text,
    #      QPalette::ColorRole textRole)
    if not self._needStyle():
      return
    QPalette._refuseCount(textRole)
    self.uglySide.call(
        'ritual_ZN13QStylePainter12drawItemTextERK5QRectiRK8QPalettebRK7QSt'
        'ringNS3_9ColorRoleE',
        self._valueOf(r), flags, self._valueOf(pal), enabled, text,
        textRole.value,
    )

  @overload(QRect, int, QPixmap)
  def drawItemPixmap(self, r: QRect, flags: int, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'void QStylePainter::drawItemPixmap(const QRect &r, int flags,
    const QPixmap &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylepainter.html#drawItemPixmap

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    flags : int
      Passed on as it is.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      It has no style, or paints on nothing.
    """
    #  void QStylePainter::drawItemPixmap(const QRect &r, int flags, const
    #      QPixmap &pixmap)
    if not self._needStyle():
      return
    self.uglySide.call(
        'ritual_ZN13QStylePainter14drawItemPixmapERK5QRectiRK7QPixmap',
        self._valueOf(r), flags, self._valueOf(pixmap),
    )
