"""
QTest::QTouchEventWidgetSequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qtestsupport_widgets.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QPointF
  from ..QtGui import QPointingDevice
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QPointingDevice = WAIT['QPointingDevice']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTouchEventWidgetSequence(QTest.QTouchEventSequence):
  """
  The cute side of Qt's QTest::QTouchEventWidgetSequence: a plain Python
  object standing in front of one C++ QTest::QTouchEventWidgetSequence.

  It is built on the cute 'QTest::QTouchEventSequence', as Qt's
  QTest::QTouchEventWidgetSequence is built on Qt's
  QTest::QTouchEventSequence, and has everything that class has.

  C++ hands a QTest::QTouchEventWidgetSequence around as a copy, so every C++
  QTest::QTouchEventWidgetSequence behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QTest::QTouchEventWidgetSequence that has a ritual
  and that Python can call so far, 6 names in all: 'press', 'move',
  'release', 'stationary', 'commit', 'mapToScreen'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QTest::QTouchEventWidgetSequence that Python can read are attributes, 1 in
  all: 'targetWidget'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTest::QTouchEventWidgetSequence::~QTouchEventWidgetSequence()':
    the destructor: Python removes its C++ QTest::QTouchEventWidgetSequence
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTest::QTouchEventWidgetSequence is created at the first use, not
    by 'QTest::QTouchEventWidgetSequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTest::QTouchEventWidgetSequence back gives a copy
    the ritual made for Python, in a new cute
    QTest::QTouchEventWidgetSequence.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTest::QTouchEventWidgetSequence'

  #  A C++ QTest::QTouchEventWidgetSequence Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTest_QTouchEventWidgetSequence'

  #  Qt's '~QTest::QTouchEventWidgetSequence()'. Naming it makes this a value
  #  class: Python owns every C++ QTest::QTouchEventWidgetSequence behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QTest25QTouchEventWidgetSequenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTest::QTouchEventWidgetSequence, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  targetWidget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetWidget.GET
  def _getTargetWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    QTest::QTouchEventWidgetSequence::targetWidget'.
    """
    #  reads the data member QWidget *
    #      QTest::QTouchEventWidgetSequence::targetWidget
    address = self.uglySide.call(
        'ritual_get_5QTest25QTouchEventWidgetSequence12targetWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @targetWidget.SET
  def _setTargetWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    QTest::QTouchEventWidgetSequence::targetWidget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('targetWidget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      QTest::QTouchEventWidgetSequence::targetWidget
    self.uglySide.call(
        'ritual_set_5QTest25QTouchEventWidgetSequence12targetWidget',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTouchEventWidgetSequence:
    """
    Gives a new QTest::QTouchEventWidgetSequence made by Qt's copy
    constructor: a C++ QTest::QTouchEventWidgetSequence of its own, which
    Python owns, holding what this one holds.
    """
    return QTouchEventWidgetSequence(self)

  def __deepcopy__(self, memo: dict) -> QTouchEventWidgetSequence:
    """As '__copy__': C++ copies a QTest::QTouchEventWidgetSequence whole."""
    return QTouchEventWidgetSequence(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget, QPointingDevice, bool)
  @overload(QWidget, NoneType, bool)
  @overload(NoneType, QPointingDevice, bool)
  @overload(NoneType, NoneType, bool)
  def __init__(
      self,
      widget: Optional[QWidget],
      aDevice: Optional[QPointingDevice],
      autoCommit: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence(QWidget
    *widget, QPointingDevice *aDevice, bool autoCommit)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    aDevice : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    autoCommit : bool
      Passed on as it is.
    """
    #  QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence(QWidget
    #      *widget, QPointingDevice *aDevice, bool autoCommit)
    self._noteCreation(QTouchEventWidgetSequence, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN5QTest25QTouchEventWidgetSequenceC1EP7QWidgetP15QPointing'
        'Deviceb',
        self._addressOf(widget), self._addressOf(aDevice), autoCommit,
    ))

  @overload(THIS)
  def __init__(self, other: QTouchEventWidgetSequence) -> None:
    """
    Notes what was given, for Qt's
    'QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence(const
    QTest::QTouchEventWidgetSequence &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html

    Parameters
    ----------

    other : QTouchEventWidgetSequence
      Passed on as a value: Qt reads the C++
      QTest::QTouchEventWidgetSequence, which stays Python's own.
    """
    #  QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence(const
    #      QTest::QTouchEventWidgetSequence &other)
    self._noteCreation(QTouchEventWidgetSequence, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN5QTest25QTouchEventWidgetSequenceC1ERKS0_',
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

  @overload(int, QPoint)
  @overload(int, QPoint, QWidget)
  @overload(int, QPoint, NoneType)
  def press(
      self,
      touchId: int,
      pt: QPoint,
      widget: Optional[QWidget] = None,
  ) -> Optional[QTouchEventWidgetSequence]:
    """
    Calls Qt's 'QTouchEventWidgetSequence
    &QTest::QTouchEventWidgetSequence::press(int touchId, const QPoint &pt,
    QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#press

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventWidgetSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventWidgetSequence &QTest::QTouchEventWidgetSequence::press(int
    #      touchId, const QPoint &pt, QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN5QTest25QTouchEventWidgetSequence5pressEiRK6QPointP7QWidg'
        'et',
        touchId, self._valueOf(pt), self._addressOf(widget),
    )
    return QTouchEventWidgetSequence._cuteAt(address)

  @overload(int, QPoint)
  @overload(int, QPoint, QWidget)
  @overload(int, QPoint, NoneType)
  def move(
      self,
      touchId: int,
      pt: QPoint,
      widget: Optional[QWidget] = None,
  ) -> Optional[QTouchEventWidgetSequence]:
    """
    Calls Qt's 'QTouchEventWidgetSequence
    &QTest::QTouchEventWidgetSequence::move(int touchId, const QPoint &pt,
    QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#move

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventWidgetSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventWidgetSequence &QTest::QTouchEventWidgetSequence::move(int
    #      touchId, const QPoint &pt, QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN5QTest25QTouchEventWidgetSequence4moveEiRK6QPointP7QWidge'
        't',
        touchId, self._valueOf(pt), self._addressOf(widget),
    )
    return QTouchEventWidgetSequence._cuteAt(address)

  @overload(int, QPoint)
  @overload(int, QPoint, QWidget)
  @overload(int, QPoint, NoneType)
  def release(
      self,
      touchId: int,
      pt: QPoint,
      widget: Optional[QWidget] = None,
  ) -> Optional[QTouchEventWidgetSequence]:
    """
    Calls Qt's 'QTouchEventWidgetSequence
    &QTest::QTouchEventWidgetSequence::release(int touchId, const QPoint &pt,
    QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#release

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventWidgetSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventWidgetSequence
    #      &QTest::QTouchEventWidgetSequence::release(int touchId, const
    #      QPoint &pt, QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN5QTest25QTouchEventWidgetSequence7releaseEiRK6QPointP7QWi'
        'dget',
        touchId, self._valueOf(pt), self._addressOf(widget),
    )
    return QTouchEventWidgetSequence._cuteAt(address)

  @overload(int)
  def stationary(self, touchId: int) -> Optional[QTouchEventWidgetSequence]:
    """
    Calls Qt's 'QTouchEventWidgetSequence
    &QTest::QTouchEventWidgetSequence::stationary(int touchId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#stationary

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    Returns
    -------

    Optional[QTouchEventWidgetSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventWidgetSequence
    #      &QTest::QTouchEventWidgetSequence::stationary(int touchId)
    address = self.uglySide.call(
        'ritual_ZN5QTest25QTouchEventWidgetSequence10stationaryEi', touchId,
    )
    return QTouchEventWidgetSequence._cuteAt(address)

  @overload()
  @overload(bool)
  def commit(self, processEvents: bool = True) -> bool:
    """
    Calls Qt's 'bool QTest::QTouchEventWidgetSequence::commit(bool
    processEvents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#commit

    Parameters
    ----------

    processEvents : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QTest::QTouchEventWidgetSequence::commit(bool processEvents)
    ritual = 'ritual_ZN5QTest25QTouchEventWidgetSequence6commitEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QTest25QTouchEventWidgetSequence6commitEb'
    return self.uglySide.call(ritual, processEvents)

  @overload(QWidget, QPoint)
  @overload(NoneType, QPoint)
  def mapToScreen(self, widget: Optional[QWidget], pt: QPoint) -> QPointF:
    """
    Calls Qt's 'QPointF QTest::QTouchEventWidgetSequence::mapToScreen(QWidget
    *widget, const QPoint &pt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventwidgetsequence.html#mapToScreen

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QTest::QTouchEventWidgetSequence::mapToScreen(QWidget *widget,
    #      const QPoint &pt)
    address = self.uglySide.call(
        'ritual_ZN5QTest25QTouchEventWidgetSequence11mapToScreenEP7QWidgetR'
        'K6QPoint',
        self._addressOf(widget), self._valueOf(pt),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)
