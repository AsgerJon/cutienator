"""
QCustomSeriesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QCustomSeriesData in
#  'QtGraphs/private/qcustomseriesdata_p.h', a header ClassGenerator writes
#  no class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from ..QtCore import QList, QMap, QObject, QVariant


class QCustomSeriesData(QObject):
  """
  The cute side of Qt's QCustomSeriesData: one item of a QCustomSeries, what
  QML calls a 'CustomSeriesData'. 'QCustomSeries.dataItems()' gives them, and
  each has the map 'append' or 'insert' was handed for it:

    series = QCustomSeries()
    series.append({'x': QVariant(1.0)})
    item, = series.dataItems()
    item.setData({'x': QVariant(2.0)})
    series.update.emit()

  It is built on the cute 'QObject', as Qt's QCustomSeriesData is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. A QCustomSeries
  and QML make them, and Qt hands them out.

  What exists
  -----------

  Every function Qt's QCustomSeriesData offers a program, 2 in all: 'data'
  and 'setData'. Qt exports neither of them, so each goes through the
  property 'data' Qt gives the object for QML.

  What to expect
  --------------

  - Qt has no signal for a change of an item. The graph shows the new data
    the next time it draws the series: 'update' of the series has it do so.
  - Its 'parent()' is the series it is an item of.
  - Qt removes it by 'remove' and 'clear' of the series, and together with
    the series. Every call on the cute object, and every use of it as an
    argument, then raises 'RuntimeError', and nothing reaches C++. The series
    would go on reading one that went in another way: 'deleteLater' raises
    'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustomSeriesData'

  #  A program may use a QCustomSeriesData and may not make one by its name:
  #  a QCustomSeries makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = "its QCustomSeries, or by 'remove' of that"

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def data(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QCustomSeriesData::data() const', by the property
    of that name.

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it: a change
      of it changes no item, 'setData' does.
    """
    #  QVariantMap QCustomSeriesData::data() const
    address = self.uglySide.call('ritual_cute_custom_series_data_data')
    return QMap[str, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMap[str, QVariant])
  def setData(self, newData: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QCustomSeriesData::setData(const QVariantMap &newData)',
    by the property 'data'.

    Parameters
    ----------

    newData : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QCustomSeriesData::setData(const QVariantMap &newData)
    self.uglySide.call(
        'ritual_cute_custom_series_data_set_data', self._valueOf(newData))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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


#  Qt's 'QList<QCustomSeriesData *>': the list of QCustomSeriesData, which
#  'QList[QCustomSeriesData]' gives. It is made here, so that there is one as
#  soon as there can be a QCustomSeriesData.
QList.createSpecialization(
    QCustomSeriesData, 'address',
    make='ritual_cute_list_make_custom_series_data',
    add='ritual_cute_list_add_custom_series_data',
    size='ritual_cute_list_size_custom_series_data',
    at='ritual_cute_list_at_custom_series_data',
    drop='ritual_cute_list_drop_custom_series_data',
)
