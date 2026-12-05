"""
QAbstractAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qabstractaxis_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QAbstractAxis, QGraphsView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphsView = WAIT['QGraphsView']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAxisPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractAxisPrivate: a plain Python object standing
  in front of one C++ QAbstractAxisPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAbstractAxisPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractAxisPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'setGraph', 'setMin', 'setMax',
  'setRange', 'min', 'max', 'handleRangeChanged', 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractAxisPrivate that Python can read are attributes, 16 in all:
  'm_graph', 'm_visible', 'm_lineVisible', 'm_gridVisible',
  'm_subGridVisible', 'm_labelsVisible', 'm_labelsAngle', 'm_labelDelegate',
  'm_titleVisible', 'm_titleColor', 'm_titleFont', 'm_title', 'm_alignment',
  'm_textElide', 'm_subColor', 'm_color'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractAxisPrivate::~QAbstractAxisPrivate()': the destructor:
    Python never removes a C++ QAbstractAxisPrivate.
  - Qt's 'const QAbstractAxis *QAbstractAxisPrivate::q_func() const': takes
    in Python what 'QAbstractAxis *QAbstractAxisPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QAbstractAxisPrivate is created at the first use, not by
    'QAbstractAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractAxisPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QAbstractAxisPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractAxisPrivate'

  #  The functions Qt calls itself that QAbstractAxisPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setMin': (
          ('_ZN20QAbstractAxisPrivate6setMinERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'setMax': (
          ('_ZN20QAbstractAxisPrivate6setMaxERK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'setRange': (
          ('_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
          ('_ZN20QAbstractAxisPrivate8setRangeEdd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'min': (
          ('_ZN20QAbstractAxisPrivate3minEv',
           ('double', 'number', ''),
           ()),
      ),
      'max': (
          ('_ZN20QAbstractAxisPrivate3maxEv',
           ('double', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractAxisPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_graph = Field()
  m_visible = Field()
  m_lineVisible = Field()
  m_gridVisible = Field()
  m_subGridVisible = Field()
  m_labelsVisible = Field()
  m_labelsAngle = Field()
  m_labelDelegate = Field()
  m_titleVisible = Field()
  m_titleColor = Field()
  m_titleFont = Field()
  m_title = Field()
  m_alignment = Field()
  m_textElide = Field()
  m_subColor = Field()
  m_color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.GET
  def _getM_graph(self) -> Optional[QGraphsView]:
    """
    Reads Qt's data member 'QGraphsView * QAbstractAxisPrivate::m_graph'.
    """
    #  reads the data member QGraphsView * QAbstractAxisPrivate::m_graph
    address = self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_graph')
    from . import QGraphsView
    return QGraphsView._cuteAt(address)

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_visible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_visible
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate9m_visible')

  @m_lineVisible.GET
  def _getM_lineVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_lineVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_lineVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_lineVisible',
    )

  @m_gridVisible.GET
  def _getM_gridVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_gridVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_gridVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_gridVisible',
    )

  @m_subGridVisible.GET
  def _getM_subGridVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_subGridVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_subGridVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate16m_subGridVisible',
    )

  @m_labelsVisible.GET
  def _getM_labelsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_labelsVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_labelsVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate15m_labelsVisible',
    )

  @m_labelsAngle.GET
  def _getM_labelsAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QAbstractAxisPrivate::m_labelsAngle'.
    """
    #  reads the data member qreal QAbstractAxisPrivate::m_labelsAngle
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate13m_labelsAngle',
    )

  @m_labelDelegate.GET
  def _getM_labelDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QAbstractAxisPrivate::m_labelDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QAbstractAxisPrivate::m_labelDelegate
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate15m_labelDelegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_titleVisible.GET
  def _getM_titleVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAxisPrivate::m_titleVisible'.
    """
    #  reads the data member bool QAbstractAxisPrivate::m_titleVisible
    return self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate14m_titleVisible',
    )

  @m_titleColor.GET
  def _getM_titleColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QAbstractAxisPrivate::m_titleColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QAbstractAxisPrivate::m_titleColor
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate12m_titleColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_titleFont.GET
  def _getM_titleFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QAbstractAxisPrivate::m_titleFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QAbstractAxisPrivate::m_titleFont
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_titleFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractAxisPrivate::m_title'.
    """
    #  reads the data member QString QAbstractAxisPrivate::m_title
    return self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_title')

  @m_alignment.GET
  def _getM_alignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QAbstractAxisPrivate::m_alignment'.
    """
    #  reads the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_alignment',
    ))

  @m_textElide.GET
  def _getM_textElide(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode
    QAbstractAxisPrivate::m_textElide'.
    """
    #  reads the data member Qt::TextElideMode
    #      QAbstractAxisPrivate::m_textElide
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate11m_textElide',
    ))

  @m_subColor.GET
  def _getM_subColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QAbstractAxisPrivate::m_subColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractAxisPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QAbstractAxisPrivate::m_subColor
    address = self.uglySide.call(
        'ritual_get_20QAbstractAxisPrivate10m_subColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QAbstractAxisPrivate::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractAxisPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QAbstractAxisPrivate::m_color
    address = self.uglySide.call('ritual_get_20QAbstractAxisPrivate7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graph.SET
  def _setM_graph(self, value: QGraphsView) -> None:
    """
    Writes Qt's data member 'QGraphsView * QAbstractAxisPrivate::m_graph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsView
    if not isinstance(value, (QGraphsView, NoneType)):
      raise TypeException('m_graph', value, QGraphsView, NoneType)
    #  writes the data member QGraphsView * QAbstractAxisPrivate::m_graph
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate7m_graph', self._addressOf(value),
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_visible
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate9m_visible', value)

  @m_lineVisible.SET
  def _setM_lineVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_lineVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lineVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_lineVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_lineVisible', value,
    )

  @m_gridVisible.SET
  def _setM_gridVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_gridVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_gridVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_gridVisible', value,
    )

  @m_subGridVisible.SET
  def _setM_subGridVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_subGridVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_subGridVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_subGridVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate16m_subGridVisible', value,
    )

  @m_labelsVisible.SET
  def _setM_labelsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_labelsVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_labelsVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate15m_labelsVisible', value,
    )

  @m_labelsAngle.SET
  def _setM_labelsAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QAbstractAxisPrivate::m_labelsAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_labelsAngle', value, int, float)
    #  writes the data member qreal QAbstractAxisPrivate::m_labelsAngle
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate13m_labelsAngle', value,
    )

  @m_labelDelegate.SET
  def _setM_labelDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QAbstractAxisPrivate::m_labelDelegate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_labelDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QAbstractAxisPrivate::m_labelDelegate
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate15m_labelDelegate',
        self._addressOf(value),
    )

  @m_titleVisible.SET
  def _setM_titleVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAxisPrivate::m_titleVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_titleVisible', value, bool)
    #  writes the data member bool QAbstractAxisPrivate::m_titleVisible
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate14m_titleVisible', value,
    )

  @m_titleColor.SET
  def _setM_titleColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QAbstractAxisPrivate::m_titleColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_titleColor', value, QColor)
    #  writes the data member QColor QAbstractAxisPrivate::m_titleColor
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate12m_titleColor',
        self._valueOf(value),
    )

  @m_titleFont.SET
  def _setM_titleFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QAbstractAxisPrivate::m_titleFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_titleFont', value, QFont)
    #  writes the data member QFont QAbstractAxisPrivate::m_titleFont
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_titleFont',
        self._valueOf(value),
    )

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractAxisPrivate::m_title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString QAbstractAxisPrivate::m_title
    self.uglySide.call('ritual_set_20QAbstractAxisPrivate7m_title', value)

  @m_alignment.SET
  def _setM_alignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    QAbstractAxisPrivate::m_alignment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_alignment', value.value,
    )

  @m_textElide.SET
  def _setM_textElide(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode
    QAbstractAxisPrivate::m_textElide'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('m_textElide', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode
    #      QAbstractAxisPrivate::m_textElide
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate11m_textElide', value.value,
    )

  @m_subColor.SET
  def _setM_subColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QAbstractAxisPrivate::m_subColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_subColor', value, QColor)
    #  writes the data member QColor QAbstractAxisPrivate::m_subColor
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate10m_subColor',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QAbstractAxisPrivate::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QAbstractAxisPrivate::m_color
    self.uglySide.call(
        'ritual_set_20QAbstractAxisPrivate7m_color', self._valueOf(value),
    )

  @overload(QGraphsView)
  @overload(NoneType)
  def setGraph(self, graph: Optional[QGraphsView]) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::setGraph(QGraphsView *graph)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setGraph

    Parameters
    ----------

    graph : Optional[QGraphsView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractAxisPrivate::setGraph(QGraphsView *graph)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate8setGraphEP11QGraphsView',
        self._addressOf(graph),
    )

  @overload(QVariant)
  @abstract
  def setMin(self, min: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setMin(const QVariant &min)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setMin

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(QVariant)
  @abstract
  def setMax(self, max: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setMax(const QVariant &max)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setMax

    Parameters
    ----------

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(QVariant, QVariant)
  @abstract
  def setRange(self, min: QVariant, max: QVariant) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setRange(const QVariant &min, const
    QVariant &max)', an abstract method: a class built on
    QAbstractAxisPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setRange

    Parameters
    ----------

    min : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    max : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @overload(float, float)
  @abstract
  def setRange(self, min: float, max: float) -> None:
    """
    Qt's 'void QAbstractAxisPrivate::setRange(qreal min, qreal max)', an
    abstract method: a class built on QAbstractAxisPrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#setRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """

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
    'QAbstractAxisPrivate::QAbstractAxisPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#QAbstractAxisPrivate
    """
    #  QAbstractAxisPrivate::QAbstractAxisPrivate()
    self._noteCreation(QAbstractAxisPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN20QAbstractAxisPrivateC1Ev',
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
  def min(self) -> float:
    """
    Qt's 'qreal QAbstractAxisPrivate::min()', an abstract method: a class
    built on QAbstractAxisPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#min
    """

  @abstract
  def max(self) -> float:
    """
    Qt's 'qreal QAbstractAxisPrivate::max()', an abstract method: a class
    built on QAbstractAxisPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#max
    """

  @overload(float, float)
  def handleRangeChanged(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QAbstractAxisPrivate::handleRangeChanged(qreal min,
    qreal max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractaxisprivate.html#handleRangeChanged

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QAbstractAxisPrivate::handleRangeChanged(qreal min, qreal max)
    self.uglySide.call(
        'ritual_ZN20QAbstractAxisPrivate18handleRangeChangedEdd', min, max,
    )

  def q_func(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *QAbstractAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractaxisprivate.html#q_func

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *QAbstractAxisPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QAbstractAxisPrivate6q_funcEv')
    from . import QAbstractAxis
    return QAbstractAxis._cuteAt(address)
