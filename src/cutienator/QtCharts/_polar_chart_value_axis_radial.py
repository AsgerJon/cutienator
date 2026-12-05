"""
PolarChartValueAxisRadial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/polarchartvalueaxisradial_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means PolarChartValueAxisRadial to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtWidgets import QGraphicsItem
from . import PolarChartAxisRadial

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QValueAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QValueAxis = WAIT['QtCharts:QValueAxis']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PolarChartValueAxisRadial(PolarChartAxisRadial):
  """
  The cute side of Qt's PolarChartValueAxisRadial: a plain Python object
  standing in front of one C++ PolarChartValueAxisRadial.

  It is built on the cute 'PolarChartAxisRadial', as Qt's
  PolarChartValueAxisRadial is built on Qt's PolarChartAxisRadial, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's PolarChartValueAxisRadial that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr',
  'calculateLayout', 'createAxisLabels', 'handleTickCountChanged',
  'handleMinorTickCountChanged', 'handleLabelFormatChanged'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *PolarChartValueAxisRadial::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int PolarChartValueAxisRadial::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'PolarChartValueAxisRadial::~PolarChartValueAxisRadial()': the
    destructor: Python never removes a C++ PolarChartValueAxisRadial.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ PolarChartValueAxisRadial is created at the first use, not by
    'PolarChartValueAxisRadial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ PolarChartValueAxisRadial.
  - Qt tells when it has removed the C++ PolarChartValueAxisRadial. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString PolarChartValueAxisRadial::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/polarchartvalueaxisradial.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString PolarChartValueAxisRadial::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN25PolarChartValueAxisRadial2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'PolarChartValueAxisRadial'

  #  A C++ PolarChartValueAxisRadial Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_PolarChartValueAxisRadial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *PolarChartValueAxisRadial::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *PolarChartValueAxisRadial::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25PolarChartValueAxisRadial10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def calculateLayout(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> PolarChartValueAxisRadial::calculateLayout()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html#calculateLayout

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> PolarChartValueAxisRadial::calculateLayout() const
    ritual = 'ritual_ZNK25PolarChartValueAxisRadial15calculateLayoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25PolarChartValueAxisRadial15calculateLayoutEv'
    address = self.uglySide.call(ritual)
    return QList[float]._cuteOwning(address)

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

  @overload(QValueAxis, QGraphicsItem)
  @overload(QValueAxis, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      axis: Optional[QValueAxis],
      item: Optional[QGraphicsItem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'PolarChartValueAxisRadial::PolarChartValueAxisRadial(QValueAxis *axis,
    QGraphicsItem *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html

    Parameters
    ----------

    axis : Optional[QValueAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  PolarChartValueAxisRadial::PolarChartValueAxisRadial(QValueAxis *axis,
    #      QGraphicsItem *item)
    self._noteCreation(PolarChartValueAxisRadial, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN25PolarChartValueAxisRadialC1EP10QValueAxisP13QGraphicsIt'
        'em',
        self._addressOf(axis), self._addressOf(item, 'QGraphicsItem'),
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

  @overload(QList[float])
  def createAxisLabels(self, layout: QList[float]) -> None:
    """
    Calls Qt's 'void PolarChartValueAxisRadial::createAxisLabels(const
    QList<qreal> &layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html#createAxisLabels

    Parameters
    ----------

    layout : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void PolarChartValueAxisRadial::createAxisLabels(const QList<qreal>
    #      &layout)
    ritual = (
        'ritual_ZN25PolarChartValueAxisRadial16createAxisLabelsERK5QListIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25PolarChartValueAxisRadial16createAxisLabelsERK5QL'
          'istIdE')
    self.uglySide.call(ritual, self._valueOf(layout))

  @overload(int)
  def handleTickCountChanged(self, tick: int) -> None:
    """
    Calls Qt's 'void PolarChartValueAxisRadial::handleTickCountChanged(int
    tick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html

    Parameters
    ----------

    tick : int
      Passed on as it is.
    """
    #  void PolarChartValueAxisRadial::handleTickCountChanged(int tick)
    self.uglySide.call(
        'ritual_ZN25PolarChartValueAxisRadial22handleTickCountChangedEi',
        tick,
    )

  @overload(int)
  def handleMinorTickCountChanged(self, tick: int) -> None:
    """
    Calls Qt's 'void
    PolarChartValueAxisRadial::handleMinorTickCountChanged(int tick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html

    Parameters
    ----------

    tick : int
      Passed on as it is.
    """
    #  void PolarChartValueAxisRadial::handleMinorTickCountChanged(int tick)
    self.uglySide.call(
        'ritual_ZN25PolarChartValueAxisRadial27handleMinorTickCountChangedE'
        'i',
        tick,
    )

  @overload(str)
  def handleLabelFormatChanged(self, format: str) -> None:
    """
    Calls Qt's 'void
    PolarChartValueAxisRadial::handleLabelFormatChanged(const QString
    &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/polarchartvalueaxisradial.html

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void PolarChartValueAxisRadial::handleLabelFormatChanged(const QString
    #      &format)
    self.uglySide.call(
        'ritual_ZN25PolarChartValueAxisRadial24handleLabelFormatChangedERK7'
        'QString',
        format,
    )
