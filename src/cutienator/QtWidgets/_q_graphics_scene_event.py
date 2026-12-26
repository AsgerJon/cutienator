"""
QGraphicsSceneEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicssceneevent.h, Qt 6.12.0. Changes made here are lost,
#  save '_lookBeforeHanding', written by hand on 2026-12-22, and
#  '__said_by_address__', written by hand on 2026-12-26 (the ledger's P343),
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsSceneEvent(QEvent):
  """
  The cute side of Qt's QGraphicsSceneEvent: a plain Python object standing
  in front of one C++ QGraphicsSceneEvent.

  It is built on the cute 'QEvent', as Qt's QGraphicsSceneEvent is built on
  Qt's QEvent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsSceneEvent that has a ritual and that
  Python can call so far, 5 names in all: 'widget', 'setWidget', 'timestamp',
  'setTimestamp', 'd_func'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsSceneEvent::~QGraphicsSceneEvent()': the destructor:
    Python never removes a C++ QGraphicsSceneEvent.
  - Qt's 'QGraphicsSceneEvent::QGraphicsSceneEvent(QGraphicsSceneEventPrivate
    &dd, Type type)': names 'QGraphicsSceneEventPrivate', which has no cute
    class yet.
  - Qt's 'const QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func()
    const': takes in Python what 'QGraphicsSceneEventPrivate
    *QGraphicsSceneEvent::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGraphicsSceneEvent is created at the first use, not by
    'QGraphicsSceneEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsSceneEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsSceneEvent'

  #  C++ writes one into a QDebug by its address: the package that knows the
  #  type of that, and the class; see 'QDebug._byAddress'. By hand on
  #  2026-12-26 (the ledger's P343).
  __said_by_address__ = ('QtWidgets', 'QGraphicsSceneEvent')

  #  A C++ QGraphicsSceneEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsSceneEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QGraphicsSceneEvent::widget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneevent.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QGraphicsSceneEvent::widget() const
    address = self.uglySide.call('ritual_ZNK19QGraphicsSceneEvent6widgetEv')
    from . import QWidget
    return QWidget._cuteAt(address)

  def timestamp(self) -> int:
    """
    Calls Qt's 'quint64 QGraphicsSceneEvent::timestamp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneevent.html#timestamp
    """
    #  quint64 QGraphicsSceneEvent::timestamp() const
    return self.uglySide.call('ritual_ZNK19QGraphicsSceneEvent9timestampEv')

  def _lookBeforeHanding(self) -> None:
    """
    Raises 'ValueError' as every event does, see
    'QEvent._lookBeforeHanding', and for a 'GraphicsSceneLeave' that does not
    say which view is left: Qt reads the widget of one without looking
    whether there is any. 'setWidget' may change that, so one of those is
    looked at each time.
    """
    QEvent._lookBeforeHanding(self)
    number = self.uglySide.call('ritual_ZNK6QEvent4typeEv')
    if number != QEvent.Type.GraphicsSceneLeave.value:
      return
    self.__looks_first__ = True
    if QGraphicsSceneEvent.widget(self) is None:
      raise ValueError(
          "An event of the type 'GraphicsSceneLeave' needs the viewport of "
          "the view that is left: call its 'setWidget' first.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget)
  @overload(NoneType)
  def setWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QGraphicsSceneEvent::setWidget(QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneevent.html#setWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsSceneEvent::setWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN19QGraphicsSceneEvent9setWidgetEP7QWidget',
        self._addressOf(widget),
    )

  @overload(int)
  def setTimestamp(self, ts: int) -> None:
    """
    Calls Qt's 'void QGraphicsSceneEvent::setTimestamp(quint64 ts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneevent.html#setTimestamp

    Parameters
    ----------

    ts : int
      Passed on as it is.
    """
    #  void QGraphicsSceneEvent::setTimestamp(quint64 ts)
    self.uglySide.call('ritual_ZN19QGraphicsSceneEvent12setTimestampEy', ts)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QEvent.Type)
  def __init__(self, type: QEvent.Type) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsSceneEvent::QGraphicsSceneEvent(Type type)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneevent.html#QGraphicsSceneEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.
    """
    #  QGraphicsSceneEvent::QGraphicsSceneEvent(Type type)
    self._noteCreation(QGraphicsSceneEvent, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QGraphicsSceneEventC1EN6QEvent4TypeE',
        type.value,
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicssceneevent.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QGraphicsSceneEventPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func()
    return self.uglySide.call('ritual_ZN19QGraphicsSceneEvent6d_funcEv')
