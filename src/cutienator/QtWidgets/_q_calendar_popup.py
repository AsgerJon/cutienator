"""
QCalendarPopup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdatetimeedit_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCalendarPopup to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import Qt
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDate, QEvent, QMetaObject
  from ..QtGui import QHideEvent, QMouseEvent
  from . import QCalendarWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendarWidget = WAIT['QCalendarWidget']
  QDate = WAIT['QDate']
  QEvent = WAIT['QEvent']
  QHideEvent = WAIT['QHideEvent']
  QMouseEvent = WAIT['QMouseEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCalendarPopup(QWidget):
  """
  The cute side of Qt's QCalendarPopup: a plain Python object standing in
  front of one C++ QCalendarPopup.

  It is built on the cute 'QWidget', as Qt's QCalendarPopup is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCalendarPopup that has a ritual and that Python can
  call so far, 18 names in all: 'metaObject', 'selectedDate', 'setDate',
  'setDateRange', 'setFirstDayOfWeek', 'calendarWidget', 'setCalendarWidget',
  'activated', 'newDateSelected', 'hidingCalendar', 'resetButton',
  'dateSelected', 'dateSelectionChanged', 'hideEvent', 'mousePressEvent',
  'mouseReleaseEvent', 'event', 'verifyCalendarInstance'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QCalendarPopup that Python can read are
  attributes, 4 in all: 'calendar', 'oldDate', 'dateChanged',
  'calendarSystem'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCalendarPopup::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QCalendarPopup::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QCalendarWidget>
    QCalendarPopup::calendar': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 2 not a gap; 1 leans on 'QCalendarPopup;
  1 leans on 'vtable for QCalendarPopup', which Qt's source does not mark for
  use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QCalendarPopup is created at the first use, not by
    'QCalendarPopup(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCalendarPopup.
  - Qt tells when it has removed the C++ QCalendarPopup. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QCalendarPopup that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCalendarPopup'
  #  The signals Qt declares in QCalendarPopup, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'activated', 'newDateSelected', 'hidingCalendar', 'resetButton',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCalendarPopup, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  calendar = Field()
  oldDate = Field()
  dateChanged = Field()
  calendarSystem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @calendar.GET
  def _getCalendar(self) -> Optional[QCalendarWidget]:
    """
    Reads Qt's data member 'QPointer<QCalendarWidget>
    QCalendarPopup::calendar'.
    """
    #  reads the data member QPointer<QCalendarWidget>
    #      QCalendarPopup::calendar
    address = self.uglySide.call('ritual_get_14QCalendarPopup8calendar')
    from . import QCalendarWidget
    return QCalendarWidget._cuteAt(address)

  @oldDate.GET
  def _getOldDate(self) -> QDate:
    """
    Reads Qt's data member 'QDate QCalendarPopup::oldDate' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCalendarPopup. It keeps this object alive while it is held.
    """
    #  reads the data member QDate QCalendarPopup::oldDate
    address = self.uglySide.call('ritual_get_14QCalendarPopup7oldDate')
    from ..QtCore import QDate
    return QDate._cuteInside(address, self)

  @dateChanged.GET
  def _getDateChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QCalendarPopup::dateChanged'.
    """
    #  reads the data member bool QCalendarPopup::dateChanged
    return self.uglySide.call('ritual_get_14QCalendarPopup11dateChanged')

  @calendarSystem.GET
  def _getCalendarSystem(self) -> QCalendar:
    """
    Reads Qt's data member 'QCalendar QCalendarPopup::calendarSystem' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCalendarPopup. It keeps this object alive while
    it is held.
    """
    #  reads the data member QCalendar QCalendarPopup::calendarSystem
    address = self.uglySide.call(
        'ritual_get_14QCalendarPopup14calendarSystem',
    )
    from ..QtCore import QCalendar
    return QCalendar._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCalendarPopup::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCalendarPopup::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QCalendarPopup10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def calendarWidget(self) -> Optional[QCalendarWidget]:
    """
    Calls Qt's 'QCalendarWidget *QCalendarPopup::calendarWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#calendarWidget

    Returns
    -------

    Optional[QCalendarWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCalendarWidget *QCalendarPopup::calendarWidget() const
    address = self.uglySide.call(
        'ritual_ZNK14QCalendarPopup14calendarWidgetEv',
    )
    from . import QCalendarWidget
    return QCalendarWidget._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @oldDate.SET
  def _setOldDate(self, value: QDate) -> None:
    """
    Writes Qt's data member 'QDate QCalendarPopup::oldDate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDate
    if not isinstance(value, QDate):
      raise TypeException('oldDate', value, QDate)
    #  writes the data member QDate QCalendarPopup::oldDate
    self.uglySide.call(
        'ritual_set_14QCalendarPopup7oldDate', self._valueOf(value),
    )

  @dateChanged.SET
  def _setDateChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCalendarPopup::dateChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dateChanged', value, bool)
    #  writes the data member bool QCalendarPopup::dateChanged
    self.uglySide.call('ritual_set_14QCalendarPopup11dateChanged', value)

  @calendarSystem.SET
  def _setCalendarSystem(self, value: QCalendar) -> None:
    """
    Writes Qt's data member 'QCalendar QCalendarPopup::calendarSystem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QCalendar
    if not isinstance(value, QCalendar):
      raise TypeException('calendarSystem', value, QCalendar)
    #  writes the data member QCalendar QCalendarPopup::calendarSystem
    self.uglySide.call(
        'ritual_set_14QCalendarPopup14calendarSystem', self._valueOf(value),
    )

  @overload(QDate)
  def setDate(self, date: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::setDate(QDate date)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#setDate

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::setDate(QDate date)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup7setDateE5QDate', self._valueOf(date),
    )

  @overload(QDate, QDate)
  def setDateRange(self, min: QDate, max: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::setDateRange(QDate min, QDate max)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#setDateRange

    Parameters
    ----------

    min : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.

    max : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::setDateRange(QDate min, QDate max)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup12setDateRangeE5QDateS0_',
        self._valueOf(min), self._valueOf(max),
    )

  @overload(Qt.DayOfWeek)
  def setFirstDayOfWeek(self, dow: Qt.DayOfWeek) -> None:
    """
    Calls Qt's 'void QCalendarPopup::setFirstDayOfWeek(Qt::DayOfWeek dow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#setFirstDayOfWeek

    Parameters
    ----------

    dow : Qt.DayOfWeek
      Passed on as its number.
    """
    #  void QCalendarPopup::setFirstDayOfWeek(Qt::DayOfWeek dow)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup17setFirstDayOfWeekEN2Qt9DayOfWeekE',
        dow.value,
    )

  @overload(QCalendarWidget)
  @overload(NoneType)
  def setCalendarWidget(self, cw: Optional[QCalendarWidget]) -> None:
    """
    Calls Qt's 'void QCalendarPopup::setCalendarWidget(QCalendarWidget *cw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#setCalendarWidget

    Parameters
    ----------

    cw : Optional[QCalendarWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCalendarPopup::setCalendarWidget(QCalendarWidget *cw)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup17setCalendarWidgetEP15QCalendarWidget',
        self._addressOf(cw),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QCalendarPopup::QCalendarPopup(QWidget *parent, QCalendarWidget
    *cw, QCalendar ca)': leans on 'vtable for QCalendarPopup', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QCalendarPopup.__init__' has no cute function yet. Qt's "
        "'QCalendarPopup::QCalendarPopup(QWidget *parent, QCalendarWidget "
        "*cw, QCalendar ca)': leans on 'vtable for QCalendarPopup', which "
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

  def selectedDate(self) -> QDate:
    """
    Calls Qt's 'QDate QCalendarPopup::selectedDate()'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#selectedDate

    Returns
    -------

    QDate
      A new cute QDate around the copy Qt gave back. Python owns it.
    """
    #  QDate QCalendarPopup::selectedDate()
    address = self.uglySide.call('ritual_ZN14QCalendarPopup12selectedDateEv')
    from ..QtCore import QDate
    return QDate._cuteOwning(address)

  @overload(QDate)
  def activated(self, date: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::activated(QDate date)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#activated

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::activated(QDate date)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup9activatedE5QDate', self._valueOf(date),
    )

  @overload(QDate)
  def newDateSelected(self, newDate: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::newDateSelected(QDate newDate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#newDateSelected

    Parameters
    ----------

    newDate : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::newDateSelected(QDate newDate)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup15newDateSelectedE5QDate',
        self._valueOf(newDate),
    )

  @overload(QDate)
  def hidingCalendar(self, oldDate: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::hidingCalendar(QDate oldDate)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#hidingCalendar

    Parameters
    ----------

    oldDate : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::hidingCalendar(QDate oldDate)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup14hidingCalendarE5QDate',
        self._valueOf(oldDate),
    )

  def resetButton(self) -> None:
    """
    Calls Qt's 'void QCalendarPopup::resetButton()'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#resetButton
    """
    #  void QCalendarPopup::resetButton()
    self.uglySide.call('ritual_ZN14QCalendarPopup11resetButtonEv')

  @overload(QDate)
  def dateSelected(self, date: QDate) -> None:
    """
    Calls Qt's 'void QCalendarPopup::dateSelected(QDate date)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#dateSelected

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  void QCalendarPopup::dateSelected(QDate date)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup12dateSelectedE5QDate',
        self._valueOf(date),
    )

  def dateSelectionChanged(self) -> None:
    """
    Calls Qt's 'void QCalendarPopup::dateSelectionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#dateSelectionChanged
    """
    #  void QCalendarPopup::dateSelectionChanged()
    self.uglySide.call('ritual_ZN14QCalendarPopup20dateSelectionChangedEv')

  @overload(QHideEvent)
  @overload(NoneType)
  def hideEvent(self, a0: Optional[QHideEvent]) -> None:
    """
    Calls Qt's 'void QCalendarPopup::hideEvent(QHideEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#hideEvent

    Parameters
    ----------

    a0 : Optional[QHideEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCalendarPopup::hideEvent(QHideEvent *a0)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup9hideEventEP10QHideEvent',
        self._addressOf(a0),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QCalendarPopup::mousePressEvent(QMouseEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#mousePressEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCalendarPopup::mousePressEvent(QMouseEvent *e)
    ritual = 'ritual_ZN14QCalendarPopup15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QCalendarPopup15mousePressEventEP11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, a0: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QCalendarPopup::mouseReleaseEvent(QMouseEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#mouseReleaseEvent

    Parameters
    ----------

    a0 : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCalendarPopup::mouseReleaseEvent(QMouseEvent *a0)
    self.uglySide.call(
        'ritual_ZN14QCalendarPopup17mouseReleaseEventEP11QMouseEvent',
        self._addressOf(a0),
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QCalendarPopup::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpopup.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCalendarPopup::event(QEvent *e)
    ritual = 'ritual_ZN14QCalendarPopup5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QCalendarPopup5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  def verifyCalendarInstance(self) -> Optional[QCalendarWidget]:
    """
    Calls Qt's 'QCalendarWidget *QCalendarPopup::verifyCalendarInstance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpopup.html#verifyCalendarInstance

    Returns
    -------

    Optional[QCalendarWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCalendarWidget *QCalendarPopup::verifyCalendarInstance()
    address = self.uglySide.call(
        'ritual_ZN14QCalendarPopup22verifyCalendarInstanceEv',
    )
    from . import QCalendarWidget
    return QCalendarWidget._cuteAt(address)
