"""
DeclarativeHorizontalBarSeries binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativebarseries_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means DeclarativeHorizontalBarSeries to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQml import QQmlParserStatus
from ..QtCharts import QHorizontalBarSeries

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QVariant
  from ..QtCharts import QAbstractAxis, QBarSet
  from ..QtQuick import QQuickItem
  from . import DeclarativeBarSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAxis = WAIT['QtCharts:QAbstractAxis']
  QBarSet = WAIT['QtCharts:QBarSet']
  QQuickItem = WAIT['QQuickItem']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeclarativeHorizontalBarSeries(QHorizontalBarSeries, QQmlParserStatus):
  """
  The cute side of Qt's DeclarativeHorizontalBarSeries: a plain Python object
  standing in front of one C++ DeclarativeHorizontalBarSeries.

  It is built on the cute 'QHorizontalBarSeries', as Qt's
  DeclarativeHorizontalBarSeries is built on Qt's QHorizontalBarSeries, and
  has everything that class has. It is built on the cute 'QQmlParserStatus'
  as well, as Qt's DeclarativeHorizontalBarSeries is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DeclarativeHorizontalBarSeries that has a ritual and
  that Python can call so far, 22 names in all: 'metaObject', 'tr', 'axisX',
  'setAxisX', 'axisY', 'setAxisY', 'axisXTop', 'setAxisXTop', 'axisYRight',
  'setAxisYRight', 'at', 'append', 'insert', 'remove', 'clear', 'classBegin',
  'componentComplete', 'axisXChanged', 'axisYChanged', 'axisXTopChanged',
  'axisYRightChanged', 'appendSeriesChildren'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  DeclarativeHorizontalBarSeries that Python can read are attributes, 1 in
  all: 'm_axes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *DeclarativeHorizontalBarSeries::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int DeclarativeHorizontalBarSeries::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QObject>
    DeclarativeHorizontalBarSeries::seriesChildren()': gives a type Python
    has no way to take yet.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ DeclarativeHorizontalBarSeries is created at the first use, not
    by 'DeclarativeHorizontalBarSeries(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DeclarativeHorizontalBarSeries.
  - Qt tells when it has removed the C++ DeclarativeHorizontalBarSeries.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's DeclarativeHorizontalBarSeries that has no cute
    function yet, 'seriesChildren', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString DeclarativeHorizontalBarSeries::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#tr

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
    #  QString DeclarativeHorizontalBarSeries::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtChartsQml',
        'ritual_ZN30DeclarativeHorizontalBarSeries2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def appendSeriesChildren(
      list: Optional[int],
      element: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::appendSeriesChildren(
    QQmlListProperty<QObject> *list, QObject *element)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    element : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::appendSeriesChildren(
    #      QQmlListProperty<QObject> *list, QObject *element)
    Rituals.callFrom(
        'QtChartsQml',
        'ritual_ZN30DeclarativeHorizontalBarSeries20appendSeriesChildrenEP1'
        '6QQmlListPropertyI7QObjectEPS1_',
        list, CuteMixin._addressOf(element, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DeclarativeHorizontalBarSeries'
  #  The signals Qt declares in DeclarativeHorizontalBarSeries, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'axisXChanged', 'axisYChanged', 'axisXTopChanged', 'axisYRightChanged',
  )

  #  Qt's DeclarativeHorizontalBarSeries is built on more than one class. The
  #  part of a C++ DeclarativeHorizontalBarSeries that belongs to a class
  #  after the first begins somewhere inside the object, and the ritual named
  #  for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_DeclarativeHorizontalBarSeries_QQmlParserStatus',
  }

  #  A C++ DeclarativeHorizontalBarSeries Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DeclarativeHorizontalBarSeries'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DeclarativeHorizontalBarSeries, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_axes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axes.GET
  def _getM_axes(self) -> Optional[DeclarativeAxes]:
    """
    Reads Qt's data member 'DeclarativeAxes *
    DeclarativeHorizontalBarSeries::m_axes'.
    """
    #  reads the data member DeclarativeAxes *
    #      DeclarativeHorizontalBarSeries::m_axes
    address = self.uglySide.call(
        'ritual_get_30DeclarativeHorizontalBarSeries6m_axes',
    )
    from . import DeclarativeAxes
    return DeclarativeAxes._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *DeclarativeHorizontalBarSeries::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *DeclarativeHorizontalBarSeries::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30DeclarativeHorizontalBarSeries10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axes.SET
  def _setM_axes(self, value: DeclarativeAxes) -> None:
    """
    Writes Qt's data member 'DeclarativeAxes *
    DeclarativeHorizontalBarSeries::m_axes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import DeclarativeAxes
    if not isinstance(value, (DeclarativeAxes, NoneType)):
      raise TypeException('m_axes', value, DeclarativeAxes, NoneType)
    #  writes the data member DeclarativeAxes *
    #      DeclarativeHorizontalBarSeries::m_axes
    self.uglySide.call(
        'ritual_set_30DeclarativeHorizontalBarSeries6m_axes',
        self._addressOf(value),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisX(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::setAxisX(QAbstractAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#setAxisX

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::setAxisX(QAbstractAxis *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries8setAxisXEP13QAbstractAxi'
        's',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisY(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::setAxisY(QAbstractAxis
    *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#setAxisY

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::setAxisY(QAbstractAxis *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries8setAxisYEP13QAbstractAxi'
        's',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisXTop(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::setAxisXTop(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#setAxisXTop

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::setAxisXTop(QAbstractAxis *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries11setAxisXTopEP13QAbstrac'
        'tAxis',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def setAxisYRight(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::setAxisYRight(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#setAxisYRight

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::setAxisYRight(QAbstractAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries13setAxisYRightEP13QAbstr'
        'actAxis',
        self._addressOf(axis),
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'DeclarativeHorizontalBarSeries::DeclarativeHorizontalBarSeries(
    QQuickItem *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  DeclarativeHorizontalBarSeries::DeclarativeHorizontalBarSeries(
    #      QQuickItem *parent)
    self._noteCreation(
        DeclarativeHorizontalBarSeries, lambda: Rituals.callFrom(
            'QtChartsQml',
            'ritual_ZN30DeclarativeHorizontalBarSeriesC1EP10QQuickItem',
            self._addressOf(parent),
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

  def axisX(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *DeclarativeHorizontalBarSeries::axisX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisX

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *DeclarativeHorizontalBarSeries::axisX()
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries5axisXEv',
    )
    from ..QtCharts import QAbstractAxis
    return QAbstractAxis._cuteAt(address)

  def axisY(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *DeclarativeHorizontalBarSeries::axisY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisY

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *DeclarativeHorizontalBarSeries::axisY()
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries5axisYEv',
    )
    from ..QtCharts import QAbstractAxis
    return QAbstractAxis._cuteAt(address)

  def axisXTop(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *DeclarativeHorizontalBarSeries::axisXTop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisXTop

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *DeclarativeHorizontalBarSeries::axisXTop()
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries8axisXTopEv',
    )
    from ..QtCharts import QAbstractAxis
    return QAbstractAxis._cuteAt(address)

  def axisYRight(self) -> Optional[QAbstractAxis]:
    """
    Calls Qt's 'QAbstractAxis *DeclarativeHorizontalBarSeries::axisYRight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisYRight

    Returns
    -------

    Optional[QAbstractAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAxis *DeclarativeHorizontalBarSeries::axisYRight()
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries10axisYRightEv',
    )
    from ..QtCharts import QAbstractAxis
    return QAbstractAxis._cuteAt(address)

  @overload(int)
  def at(self, index: int) -> Optional[DeclarativeBarSet]:
    """
    Calls Qt's 'DeclarativeBarSet *DeclarativeHorizontalBarSeries::at(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#at

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[DeclarativeBarSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DeclarativeBarSet *DeclarativeHorizontalBarSeries::at(int index)
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries2atEi', index,
    )
    from . import DeclarativeBarSet
    return DeclarativeBarSet._cuteAt(address)

  @overload(str, QList[QVariant])
  def append(
      self,
      label: str,
      values: QList[QVariant],
  ) -> Optional[DeclarativeBarSet]:
    """
    Calls Qt's 'DeclarativeBarSet
    *DeclarativeHorizontalBarSeries::append(QString label, QVariantList
    values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#append

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    values : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[DeclarativeBarSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DeclarativeBarSet *DeclarativeHorizontalBarSeries::append(QString
    #      label, QVariantList values)
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries6appendE7QString5QListI8Q'
        'VariantE',
        label, self._valueOf(values),
    )
    from . import DeclarativeBarSet
    return DeclarativeBarSet._cuteAt(address)

  @overload(int, str, QList[QVariant])
  def insert(
      self,
      index: int,
      label: str,
      values: QList[QVariant],
  ) -> Optional[DeclarativeBarSet]:
    """
    Calls Qt's 'DeclarativeBarSet *DeclarativeHorizontalBarSeries::insert(int
    index, QString label, QVariantList values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    label : str
      Passed on as it is: a QString is made of it for the call.

    values : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[DeclarativeBarSet]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DeclarativeBarSet *DeclarativeHorizontalBarSeries::insert(int index,
    #      QString label, QVariantList values)
    address = self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries6insertEi7QString5QListI8'
        'QVariantE',
        index, label, self._valueOf(values),
    )
    from . import DeclarativeBarSet
    return DeclarativeBarSet._cuteAt(address)

  @overload(QBarSet)
  @overload(NoneType)
  def remove(self, barset: Optional[QBarSet]) -> bool:
    """
    Calls Qt's 'bool DeclarativeHorizontalBarSeries::remove(QBarSet
    *barset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#remove

    Parameters
    ----------

    barset : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool DeclarativeHorizontalBarSeries::remove(QBarSet *barset)
    return self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries6removeEP7QBarSet',
        self._addressOf(barset),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#clear
    """
    #  void DeclarativeHorizontalBarSeries::clear()
    self.uglySide.call('ritual_ZN30DeclarativeHorizontalBarSeries5clearEv')

  def classBegin(self) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#classBegin
    """
    #  void DeclarativeHorizontalBarSeries::classBegin()
    ritual = 'ritual_ZN30DeclarativeHorizontalBarSeries10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN30DeclarativeHorizontalBarSeries10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void DeclarativeHorizontalBarSeries::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html
    """
    #  void DeclarativeHorizontalBarSeries::componentComplete()
    ritual = 'ritual_ZN30DeclarativeHorizontalBarSeries17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30DeclarativeHorizontalBarSeries17componentComplete'
          'Ev')
    self.uglySide.call(ritual)

  @overload(QAbstractAxis)
  @overload(NoneType)
  def axisXChanged(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::axisXChanged(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisXChanged

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::axisXChanged(QAbstractAxis *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries12axisXChangedEP13QAbstra'
        'ctAxis',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def axisYChanged(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::axisYChanged(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html#axisYChanged

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::axisYChanged(QAbstractAxis *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries12axisYChangedEP13QAbstra'
        'ctAxis',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def axisXTopChanged(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::axisXTopChanged(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::axisXTopChanged(QAbstractAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries15axisXTopChangedEP13QAbs'
        'tractAxis',
        self._addressOf(axis),
    )

  @overload(QAbstractAxis)
  @overload(NoneType)
  def axisYRightChanged(self, axis: Optional[QAbstractAxis]) -> None:
    """
    Calls Qt's 'void
    DeclarativeHorizontalBarSeries::axisYRightChanged(QAbstractAxis *axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativehorizontalbarseries.html

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeHorizontalBarSeries::axisYRightChanged(QAbstractAxis
    #      *axis)
    self.uglySide.call(
        'ritual_ZN30DeclarativeHorizontalBarSeries17axisYRightChangedEP13QA'
        'bstractAxis',
        self._addressOf(axis),
    )

  @staticmethod
  def seriesChildren(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject>
    DeclarativeHorizontalBarSeries::seriesChildren()': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'DeclarativeHorizontalBarSeries.seriesChildren' has no cute "
        "function yet. Qt's 'QQmlListProperty<QObject> "
        "DeclarativeHorizontalBarSeries::seriesChildren()': gives a type "
        "Python has no way to take yet.")
