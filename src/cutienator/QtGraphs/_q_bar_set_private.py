"""
QBarSetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qbarset_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QBarSetPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QBarSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QBarSetPrivate(QObjectPrivate):
  """
  The cute side of Qt's QBarSetPrivate: a plain Python object standing in
  front of one C++ QBarSetPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QBarSetPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBarSetPrivate that has a ritual and that Python can
  call so far, 13 names in all: 'q_func', 'append', 'insert', 'remove',
  'replace', 'pos', 'value', 'setVisualsDirty', 'visualsDirty',
  'setLabelsDirty', 'labelsDirty', 'setBarSelected', 'isBarSelected'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QBarSetPrivate that Python can read are attributes, 10 in all: 'm_label',
  'm_values', 'm_selectedBars', 'm_color', 'm_borderColor', 'm_labelColor',
  'm_selectedColor', 'm_borderWidth', 'm_visualsDirty', 'm_labelsDirty'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBarSet *QBarSetPrivate::q_func() const': takes in Python
    what 'QBarSet *QBarSetPrivate::q_func()' takes.
  - Qt's 'QBarSetPrivate::~QBarSetPrivate()': the destructor: Python never
    removes a C++ QBarSetPrivate.

  What to expect
  --------------

  - The C++ QBarSetPrivate is created at the first use, not by
    'QBarSetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBarSetPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarSetPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  What C++ makes a QBarSetPrivate of, unasked, where a QBarSetPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QBarSetPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  A C++ QBarSetPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBarSetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBarSetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_label = Field()
  m_values = Field()
  m_selectedBars = Field()
  m_color = Field()
  m_borderColor = Field()
  m_labelColor = Field()
  m_selectedColor = Field()
  m_borderWidth = Field()
  m_visualsDirty = Field()
  m_labelsDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_label.GET
  def _getM_label(self) -> str:
    """
    Reads Qt's data member 'QString QBarSetPrivate::m_label'.
    """
    #  reads the data member QString QBarSetPrivate::m_label
    return self.uglySide.call('ritual_get_14QBarSetPrivate7m_label')

  @m_values.GET
  def _getM_values(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> QBarSetPrivate::m_values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QBarSetPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPointF> QBarSetPrivate::m_values
    address = self.uglySide.call('ritual_get_14QBarSetPrivate8m_values')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_selectedBars.GET
  def _getM_selectedBars(self) -> QSet['qint64']:
    """
    Reads Qt's data member 'QSet<qsizetype> QBarSetPrivate::m_selectedBars'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QBarSetPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSet<qsizetype> QBarSetPrivate::m_selectedBars
    address = self.uglySide.call(
        'ritual_get_14QBarSetPrivate14m_selectedBars',
    )
    return QSet['qint64']._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBarSetPrivate::m_color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBarSetPrivate::m_color
    address = self.uglySide.call('ritual_get_14QBarSetPrivate7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_borderColor.GET
  def _getM_borderColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBarSetPrivate::m_borderColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBarSetPrivate::m_borderColor
    address = self.uglySide.call(
        'ritual_get_14QBarSetPrivate13m_borderColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelColor.GET
  def _getM_labelColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBarSetPrivate::m_labelColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBarSetPrivate::m_labelColor
    address = self.uglySide.call('ritual_get_14QBarSetPrivate12m_labelColor')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_selectedColor.GET
  def _getM_selectedColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBarSetPrivate::m_selectedColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBarSetPrivate::m_selectedColor
    address = self.uglySide.call(
        'ritual_get_14QBarSetPrivate15m_selectedColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_borderWidth.GET
  def _getM_borderWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QBarSetPrivate::m_borderWidth'.
    """
    #  reads the data member qreal QBarSetPrivate::m_borderWidth
    return self.uglySide.call('ritual_get_14QBarSetPrivate13m_borderWidth')

  @m_visualsDirty.GET
  def _getM_visualsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QBarSetPrivate::m_visualsDirty'.
    """
    #  reads the data member bool QBarSetPrivate::m_visualsDirty
    return self.uglySide.call('ritual_get_14QBarSetPrivate14m_visualsDirty')

  @m_labelsDirty.GET
  def _getM_labelsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QBarSetPrivate::m_labelsDirty'.
    """
    #  reads the data member bool QBarSetPrivate::m_labelsDirty
    return self.uglySide.call('ritual_get_14QBarSetPrivate13m_labelsDirty')

  @overload(int)
  def pos(self, index: int) -> float:
    """
    Calls Qt's 'qreal QBarSetPrivate::pos(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#pos

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qreal QBarSetPrivate::pos(qsizetype index) const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate3posEx', index)

  @overload(int)
  def value(self, index: int) -> float:
    """
    Calls Qt's 'qreal QBarSetPrivate::value(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qreal QBarSetPrivate::value(qsizetype index) const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate5valueEx', index)

  def visualsDirty(self) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::visualsDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#visualsDirty
    """
    #  bool QBarSetPrivate::visualsDirty() const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate12visualsDirtyEv')

  def labelsDirty(self) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::labelsDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#labelsDirty
    """
    #  bool QBarSetPrivate::labelsDirty() const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate11labelsDirtyEv')

  @overload(int)
  def isBarSelected(self, index: int) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::isBarSelected(qsizetype index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#isBarSelected

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QBarSetPrivate::isBarSelected(qsizetype index) const
    return self.uglySide.call(
        'ritual_ZNK14QBarSetPrivate13isBarSelectedEx', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_label.SET
  def _setM_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBarSetPrivate::m_label'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_label', value, str)
    #  writes the data member QString QBarSetPrivate::m_label
    self.uglySide.call('ritual_set_14QBarSetPrivate7m_label', value)

  @m_values.SET
  def _setM_values(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> QBarSetPrivate::m_values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_values', value, QList[QPointF])
    #  writes the data member QList<QPointF> QBarSetPrivate::m_values
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate8m_values', self._valueOf(value),
    )

  @m_selectedBars.SET
  def _setM_selectedBars(self, value: QSet['qint64']) -> None:
    """
    Writes Qt's data member 'QSet<qsizetype> QBarSetPrivate::m_selectedBars'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['qint64'](value)
    if not isinstance(value, QSet['qint64']):
      raise TypeException('m_selectedBars', value, QSet['qint64'])
    #  writes the data member QSet<qsizetype> QBarSetPrivate::m_selectedBars
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate14m_selectedBars', self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBarSetPrivate::m_color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QBarSetPrivate::m_color
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate7m_color', self._valueOf(value),
    )

  @m_borderColor.SET
  def _setM_borderColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBarSetPrivate::m_borderColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_borderColor', value, QColor)
    #  writes the data member QColor QBarSetPrivate::m_borderColor
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate13m_borderColor', self._valueOf(value),
    )

  @m_labelColor.SET
  def _setM_labelColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBarSetPrivate::m_labelColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelColor', value, QColor)
    #  writes the data member QColor QBarSetPrivate::m_labelColor
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate12m_labelColor', self._valueOf(value),
    )

  @m_selectedColor.SET
  def _setM_selectedColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBarSetPrivate::m_selectedColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectedColor', value, QColor)
    #  writes the data member QColor QBarSetPrivate::m_selectedColor
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate15m_selectedColor', self._valueOf(value),
    )

  @m_borderWidth.SET
  def _setM_borderWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QBarSetPrivate::m_borderWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_borderWidth', value, int, float)
    #  writes the data member qreal QBarSetPrivate::m_borderWidth
    self.uglySide.call('ritual_set_14QBarSetPrivate13m_borderWidth', value)

  @m_visualsDirty.SET
  def _setM_visualsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBarSetPrivate::m_visualsDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visualsDirty', value, bool)
    #  writes the data member bool QBarSetPrivate::m_visualsDirty
    self.uglySide.call('ritual_set_14QBarSetPrivate14m_visualsDirty', value)

  @m_labelsDirty.SET
  def _setM_labelsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBarSetPrivate::m_labelsDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsDirty', value, bool)
    #  writes the data member bool QBarSetPrivate::m_labelsDirty
    self.uglySide.call('ritual_set_14QBarSetPrivate13m_labelsDirty', value)

  @overload(bool)
  def setVisualsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::setVisualsDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarsetprivate.html#setVisualsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QBarSetPrivate::setVisualsDirty(bool dirty)
    self.uglySide.call('ritual_ZN14QBarSetPrivate15setVisualsDirtyEb', dirty)

  @overload(bool)
  def setLabelsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::setLabelsDirty(bool dirty)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#setLabelsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QBarSetPrivate::setLabelsDirty(bool dirty)
    self.uglySide.call('ritual_ZN14QBarSetPrivate14setLabelsDirtyEb', dirty)

  @overload(int, bool, bool)
  def setBarSelected(
      self,
      index: int,
      selected: bool,
      callSignal: bool,
  ) -> bool:
    """
    Calls Qt's 'void QBarSetPrivate::setBarSelected(qsizetype index, bool
    selected, bool &callSignal)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#setBarSelected

    Parameters
    ----------

    index : int
      Passed on as it is.

    selected : bool
      Passed on as it is.

    callSignal : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    bool
      What Qt left in 'callSignal', in that order.
    """
    #  void QBarSetPrivate::setBarSelected(qsizetype index, bool selected,
    #      bool &callSignal)
    callSignal = ctypes.c_bool(callSignal)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate14setBarSelectedExbRb',
        index, selected, ctypes.addressof(callSignal),
    )
    return callSignal.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, label: str) -> None:
    """
    Notes what was given, for Qt's 'QBarSetPrivate::QBarSetPrivate(const
    QString &label)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#QBarSetPrivate

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QBarSetPrivate::QBarSetPrivate(const QString &label)
    self._noteCreation(QBarSetPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN14QBarSetPrivateC1ERK7QString', label,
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

  def q_func(self) -> Optional[QBarSet]:
    """
    Calls Qt's 'QBarSet *QBarSetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#q_func

    Returns
    -------

    Optional[QBarSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBarSet *QBarSetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QBarSetPrivate6q_funcEv')
    from . import QBarSet
    return QBarSet._cuteAt(address)

  @overload(QPointF)
  def append(self, value: QPointF) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(QPointF value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    value : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QBarSetPrivate::append(QPointF value)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendE7QPointF',
        self._valueOf(value, 'QPointF'),
    )

  @overload(QList[QPointF])
  def append(self, values: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(const QList<QPointF> &values)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    values : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarSetPrivate::append(const QList<QPointF> &values)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendERK5QListI7QPointFE',
        self._valueOf(values),
    )

  @overload(QList[float])
  def append(self, values: QList[float]) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(const QList<qreal> &values)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    values : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarSetPrivate::append(const QList<qreal> &values)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendERK5QListIdE',
        self._valueOf(values),
    )

  @overload(int, float)
  def insert(self, index: int, value: float) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::insert(qsizetype index, qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QBarSetPrivate::insert(qsizetype index, qreal value)
    self.uglySide.call('ritual_ZN14QBarSetPrivate6insertExd', index, value)

  @overload(int, QPointF)
  def insert(self, index: int, value: QPointF) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::insert(qsizetype index, QPointF value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QBarSetPrivate::insert(qsizetype index, QPointF value)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6insertEx7QPointF',
        index, self._valueOf(value, 'QPointF'),
    )

  @overload(int, int)
  def remove(self, index: int, count: int) -> int:
    """
    Calls Qt's 'qsizetype QBarSetPrivate::remove(qsizetype index, qsizetype
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  qsizetype QBarSetPrivate::remove(qsizetype index, qsizetype count)
    return self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6removeExx', index, count,
    )

  @overload(int, float)
  def replace(self, index: int, value: float) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::replace(qsizetype index, qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QBarSetPrivate::replace(qsizetype index, qreal value)
    self.uglySide.call('ritual_ZN14QBarSetPrivate7replaceExd', index, value)
