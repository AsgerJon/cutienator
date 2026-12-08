"""
QQuickWeekNumberColumn binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickweeknumbercolumn_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickWeekNumberColumn to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QQuickControl

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QLocale, QMarginsF, QMetaObject, QRectF, QVariant
  from ..QtQml import QQmlComponent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLocale = WAIT['QLocale']
  QMarginsF = WAIT['QMarginsF']
  QRectF = WAIT['QRectF']


class QQuickWeekNumberColumn(QQuickControl):
  """
  The cute side of Qt's QQuickWeekNumberColumn: a plain Python object
  standing in front of one C++ QQuickWeekNumberColumn.

  It is built on the cute 'QQuickControl', as Qt's QQuickWeekNumberColumn is
  built on Qt's QQuickControl, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickWeekNumberColumn that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'month', 'year',
  'source', 'delegate', 'monthChanged', 'yearChanged', 'sourceChanged',
  'delegateChanged', 'componentComplete', 'geometryChange', 'localeChange',
  'paddingChange', 'd_func'. None can be made from Python: one comes out of a
  function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickWeekNumberColumn::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickWeekNumberColumn::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickWeekNumberColumnPrivate
    *QQuickWeekNumberColumn::d_func() const': takes in Python what
    'QQuickWeekNumberColumnPrivate *QQuickWeekNumberColumn::d_func()' takes.

  What has no ritual
  ------------------

  10 of the 27 functions Qt declares: 3 leans on 'QQuickWeekNumberColumn; 3
  leans on 'QQuickWeekNumberModel; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickWeekNumberColumn is created at the first use, not by
    'QQuickWeekNumberColumn(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWeekNumberColumn.
  - Qt tells when it has removed the C++ QQuickWeekNumberColumn. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickWeekNumberColumn that has no cute function yet,
    '__init__', 'setDelegate', 'setMonth', 'setSource', 'setYear', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWeekNumberColumn'
  #  The signals Qt declares in QQuickWeekNumberColumn, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'monthChanged', 'yearChanged', 'sourceChanged', 'delegateChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickWeekNumberColumn::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickWeekNumberColumn::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickWeekNumberColumn10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def month(self) -> int:
    """
    Calls Qt's 'int QQuickWeekNumberColumn::month() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#month
    """
    #  int QQuickWeekNumberColumn::month() const
    return self.uglySide.call('ritual_ZNK22QQuickWeekNumberColumn5monthEv')

  def year(self) -> int:
    """
    Calls Qt's 'int QQuickWeekNumberColumn::year() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#year
    """
    #  int QQuickWeekNumberColumn::year() const
    return self.uglySide.call('ritual_ZNK22QQuickWeekNumberColumn4yearEv')

  def source(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickWeekNumberColumn::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#source

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickWeekNumberColumn::source() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickWeekNumberColumn6sourceEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def delegate(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQuickWeekNumberColumn::delegate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#delegate

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQuickWeekNumberColumn::delegate() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickWeekNumberColumn8delegateEv',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickWeekNumberColumn::QQuickWeekNumberColumn(QQuickItem
    *parent)': leans on 'QQuickWeekNumberModel::yearChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickWeekNumberColumn.__init__' has no cute function yet. Qt's "
        "'QQuickWeekNumberColumn::QQuickWeekNumberColumn(QQuickItem "
        "*parent)': leans on 'QQuickWeekNumberModel::yearChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def monthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::monthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#monthChanged
    """
    #  void QQuickWeekNumberColumn::monthChanged()
    self.uglySide.call('ritual_ZN22QQuickWeekNumberColumn12monthChangedEv')

  def yearChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::yearChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#yearChanged
    """
    #  void QQuickWeekNumberColumn::yearChanged()
    self.uglySide.call('ritual_ZN22QQuickWeekNumberColumn11yearChangedEv')

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#sourceChanged
    """
    #  void QQuickWeekNumberColumn::sourceChanged()
    self.uglySide.call('ritual_ZN22QQuickWeekNumberColumn13sourceChangedEv')

  def delegateChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::delegateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#delegateChanged
    """
    #  void QQuickWeekNumberColumn::delegateChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickWeekNumberColumn15delegateChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#componentComplete
    """
    #  void QQuickWeekNumberColumn::componentComplete()
    ritual = 'ritual_ZN22QQuickWeekNumberColumn17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickWeekNumberColumn17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickWeekNumberColumn::geometryChange(const QRectF &newGeometry,
    #      const QRectF &oldGeometry)
    ritual = 'ritual_ZN22QQuickWeekNumberColumn14geometryChangeERK6QRectFS2_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickWeekNumberColumn14geometryChangeERK6QRectFS'
          '2_')
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QLocale, QLocale)
  def localeChange(self, newLocale: QLocale, oldLocale: QLocale) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::localeChange(const QLocale
    &newLocale, const QLocale &oldLocale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#localeChange

    Parameters
    ----------

    newLocale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    oldLocale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QQuickWeekNumberColumn::localeChange(const QLocale &newLocale,
    #      const QLocale &oldLocale)
    self.uglySide.call(
        'ritual_ZN22QQuickWeekNumberColumn12localeChangeERK7QLocaleS2_',
        self._valueOf(newLocale), self._valueOf(oldLocale),
    )

  @overload(QMarginsF, QMarginsF)
  def paddingChange(
      self,
      newPadding: QMarginsF,
      oldPadding: QMarginsF,
  ) -> None:
    """
    Calls Qt's 'void QQuickWeekNumberColumn::paddingChange(const QMarginsF
    &newPadding, const QMarginsF &oldPadding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#paddingChange

    Parameters
    ----------

    newPadding : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.

    oldPadding : QMarginsF
      Passed on as a value: Qt reads the C++ QMarginsF, which stays Python's
      own.
    """
    #  void QQuickWeekNumberColumn::paddingChange(const QMarginsF
    #      &newPadding, const QMarginsF &oldPadding)
    ritual = (
        'ritual_ZN22QQuickWeekNumberColumn13paddingChangeERK9QMarginsFS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickWeekNumberColumn13paddingChangeERK9QMargins'
          'FS2_')
    self.uglySide.call(
        ritual, self._valueOf(newPadding), self._valueOf(oldPadding),
    )

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuickWeekNumberColumnPrivate
    *QQuickWeekNumberColumn::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickweeknumbercolumn.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuickWeekNumberColumnPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QQuickWeekNumberColumnPrivate *QQuickWeekNumberColumn::d_func()
    return self.uglySide.call('ritual_ZN22QQuickWeekNumberColumn6d_funcEv')

  @staticmethod
  def setDelegate(*__, **_) -> Never:
    """
    Qt's 'void QQuickWeekNumberColumn::setDelegate(QQmlComponent *delegate)':
    leans on 'QQuickWeekNumberColumn::delegateChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickWeekNumberColumn.setDelegate' has no cute function yet. "
        "Qt's 'void QQuickWeekNumberColumn::setDelegate(QQmlComponent "
        "*delegate)': leans on 'QQuickWeekNumberColumn::delegateChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setMonth(*__, **_) -> Never:
    """
    Qt's 'void QQuickWeekNumberColumn::setMonth(int month)': leans on
    'QQuickWeekNumberModel::monthChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWeekNumberColumn.setMonth' has no cute function yet. Qt's "
        "'void QQuickWeekNumberColumn::setMonth(int month)': leans on "
        "'QQuickWeekNumberModel::monthChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setSource(*__, **_) -> Never:
    """
    Qt's 'void QQuickWeekNumberColumn::setSource(const QVariant &source)':
    leans on 'QQuickWeekNumberColumn::sourceChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickWeekNumberColumn.setSource' has no cute function yet. Qt's "
        "'void QQuickWeekNumberColumn::setSource(const QVariant &source)': "
        "leans on 'QQuickWeekNumberColumn::sourceChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setYear(*__, **_) -> Never:
    """
    Qt's 'void QQuickWeekNumberColumn::setYear(int year)': leans on
    'QQuickWeekNumberModel::yearChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWeekNumberColumn.setYear' has no cute function yet. Qt's "
        "'void QQuickWeekNumberColumn::setYear(int year)': leans on "
        "'QQuickWeekNumberModel::yearChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
