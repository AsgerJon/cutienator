"""
QWaylandInputMethodControl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandinputmethodcontrol.h, Qt 6.12.0. Changes made
#  here are lost, save '__init__', 'defaultSeatChanged', 'inputMethodEvent',
#  'inputMethodQuery', 'setEnabled', 'setSurface', 'surfaceDisabled',
#  'surfaceEnabled', 'updateTextInput', written by hand on 2026-12-07 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..QtCore import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional
  from ..QtGui import QInputMethodEvent

  from ..QtCore import QMetaObject, QVariant
  from . import QWaylandInputMethodControlPrivate, QWaylandSurface


class QWaylandInputMethodControl(QObject):
  """
  The cute side of Qt's QWaylandInputMethodControl: a plain Python object
  standing in front of one C++ QWaylandInputMethodControl.

  It is built on the cute 'QObject', as Qt's QWaylandInputMethodControl is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandInputMethodControl that has a ritual and
  that Python can call so far, 13 names in all: 'metaObject', 'd_func',
  'enabled', 'enabledChanged', 'updateInputMethod', 'defaultSeatChanged',
  'inputMethodEvent', 'inputMethodQuery', 'setEnabled', 'setSurface',
  'surfaceDisabled', 'surfaceEnabled', 'updateTextInput'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandInputMethodControl::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QWaylandInputMethodControl::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandInputMethodControlPrivate
    *QWaylandInputMethodControl::d_func() const': takes in Python what
    'QWaylandInputMethodControlPrivate *QWaylandInputMethodControl::d_func()'
    takes.

  What has no ritual
  ------------------

  5 of the 22 functions Qt declares: 2 not a gap; 2 forbidden; 1 leans on
  'QWaylandInputMethodControl'. 9 more, which lean on what Qt's library
  keeps to itself, have rituals written by hand; see 'What to expect'.

  What to expect
  --------------

  - Qt makes a C++ QWaylandInputMethodControl itself for each surface a
    compositor initializes, which 'QWaylandSurface.inputMethodControl'
    gives. One Python makes is made at once by
    'QWaylandInputMethodControl(surface)', as in C++, with the surface as
    its parent.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandInputMethodControl.
  - Qt tells when it has removed the C++ QWaylandInputMethodControl. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - '__init__', 'defaultSeatChanged', 'inputMethodEvent',
    'inputMethodQuery', 'setEnabled', 'setSurface', 'surfaceDisabled',
    'surfaceEnabled' and 'updateTextInput' are written by hand, called as
    C++ calls them, as 'control.setSurface(surface)'; 'defaultSeatChanged',
    'surfaceDisabled' and 'surfaceEnabled', which C++ marks 'private',
    too. Qt's library keeps the whole class to itself, and the three text
    inputs whose functions it calls, so their rituals stand on Qt's own
    code, copied into the ritual file with what the moc of Qt writes for
    the class, over the functions of QWaylandInputMethodControlPrivate,
    which Qt's library offers. A wrong argument is refused with
    'TypeException'. None is refused for the surface of '__init__' and
    'setSurface', and for the event of 'inputMethodEvent', which Qt reads
    at once; '__init__' raises 'ValueError' for a surface with no
    compositor, which Qt's code would read.
  - A QWaylandInputMethodControl Python makes has the meta-object of that
    copy, a second one: 'qobject_cast' between it and Qt's own does not
    match. One Qt made has Qt's own. The signals reach Python from both.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandInputMethodControl'
  #  The signals Qt declares in QWaylandInputMethodControl, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('enabledChanged', 'updateInputMethod')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandInputMethodControl::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandInputMethodControl::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QWaylandInputMethodControl10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QWaylandInputMethodControl::enabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#enabled
    """
    #  bool QWaylandInputMethodControl::enabled() const
    return self.uglySide.call(
        'ritual_ZNK26QWaylandInputMethodControl7enabledEv',
    )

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

  def __init__(self, surface: QWaylandSurface) -> None:
    """
    Calls Qt's 'QWaylandInputMethodControl::QWaylandInputMethodControl(
    QWaylandSurface *surface)', at once, as C++ does: the control of the
    input method for 'surface', its child, which follows the text inputs of
    the compositor's default seat. Written by hand on 2026-12-07: Qt's
    library keeps the whole class to itself, so the ritual makes it of Qt's
    own code, copied into the ritual file with what the moc of Qt writes
    for it.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html

    Qt makes one itself for each surface a compositor initializes, which
    'QWaylandSurface.inputMethodControl' gives. One made here has the
    meta-object of the copy, a second one beside the one Qt's library
    keeps: its signals and functions are Qt's, but 'qobject_cast' to Qt's
    own QWaylandInputMethodControl does not match it.

    Parameters
    ----------

    surface : QWaylandSurface
      The surface, passed on as the address of its C++ object. It has to
      be one a compositor has initialized: Qt's code reads its compositor,
      and the default seat of that, at once.

    Raises
    ------

    TypeException
      'surface' is no QWaylandSurface. None too: Qt reads the surface.

    ValueError
      'surface' has no compositor: Qt's code would read the one that is not
      there. Nothing is made.
    """
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QWaylandSurface
    if not isinstance(surface, QWaylandSurface):
      raise TypeException('surface', surface, QWaylandSurface)
    if surface.compositor() is None:
      raise ValueError(
          "Qt's 'QWaylandInputMethodControl::QWaylandInputMethodControl' "
          "reads the compositor of the surface at once, and this surface "
          "has none: give one a compositor has initialized.")

    def create() -> int:
      """Makes the C++ object, or raises where the ritual made none."""
      #  QWaylandInputMethodControl::QWaylandInputMethodControl(
      #      QWaylandSurface *surface), by hand
      address = Rituals.callFrom(
          'QtWaylandCompositor', 'ritual_cute_input_method_control_new',
          self._addressOf(surface),
      )
      if not address:
        raise ValueError(
            "Qt's 'QWaylandInputMethodControl::QWaylandInputMethodControl' "
            "reads the compositor of the surface at once, and the surface "
            "has none: nothing was made.")
      return address

    self._noteCreation(QWaylandInputMethodControl, create)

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

  def d_func(self) -> Optional[QWaylandInputMethodControlPrivate]:
    """
    Calls Qt's 'QWaylandInputMethodControlPrivate
    *QWaylandInputMethodControl::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#d_func

    Returns
    -------

    Optional[QWaylandInputMethodControlPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandInputMethodControlPrivate
    #      *QWaylandInputMethodControl::d_func()
    address = self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl6d_funcEv',
    )
    from . import QWaylandInputMethodControlPrivate
    return QWaylandInputMethodControlPrivate._cuteAt(address)

  @overload(bool)
  def enabledChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::enabledChanged(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#enabledChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QWaylandInputMethodControl::enabledChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl14enabledChangedEb', enabled,
    )

  @overload(Qt.InputMethodQueries)
  def updateInputMethod(self, queries: Qt.InputMethodQueries) -> None:
    """
    Calls Qt's 'void
    QWaylandInputMethodControl::updateInputMethod(Qt::InputMethodQueries
    queries)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#updateInputMethod

    Parameters
    ----------

    queries : Qt.InputMethodQueries
      Passed on as its number.
    """
    #  void QWaylandInputMethodControl::updateInputMethod(Qt::
    #      InputMethodQueries queries)
    self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl17updateInputMethodE6QFlagsIN'
        '2Qt16InputMethodQueryEE',
        queries.value,
    )

  def defaultSeatChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::defaultSeatChanged()',
    which Qt runs itself when the default seat of the compositor changes:
    the control leaves the text inputs of the seat it had, takes those of
    the default seat, and is enabled where one of them has the surface
    enabled. C++ marks it 'private'; cutienator takes it all the same.
    Written by hand on 2026-12-07, on Qt's own code copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#defaultSeatChanged
    """
    #  void QWaylandInputMethodControl::defaultSeatChanged(), by hand
    self.uglySide.call(
        'ritual_cute_input_method_control_default_seat_changed',
    )

  def inputMethodEvent(self, event: QInputMethodEvent) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::inputMethodEvent(
    QInputMethodEvent *event)': hands the event to the text input of the
    seat, the first there is of QWaylandTextInput, QWaylandTextInputV3 and
    QWaylandQtTextInputMethod, which sends it to its client. With none,
    Qt marks the event ignored. Written by hand on 2026-12-07, on Qt's own
    code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#inputMethodEvent

    Parameters
    ----------

    event : QInputMethodEvent
      Passed on as the address of its C++ object, which Qt reads during
      the call only: it stays Python's own. No None: Qt reads the event.

    Raises
    ------

    TypeException
      'event' is no QInputMethodEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QInputMethodEvent
    if not isinstance(event, QInputMethodEvent):
      raise TypeException('event', event, QInputMethodEvent)
    #  void QWaylandInputMethodControl::inputMethodEvent(QInputMethodEvent
    #      *event), by hand
    self.uglySide.call(
        'ritual_cute_input_method_control_input_method_event',
        self._valueOf(event),
    )

  def inputMethodQuery(
      self,
      query: Qt.InputMethodQuery,
      argument: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QWaylandInputMethodControl::inputMethodQuery(
    Qt::InputMethodQuery query, QVariant argument) const': the answer of
    the text input of the seat whose focus is the surface of the control,
    the first such of QWaylandTextInput, QWaylandTextInputV3 and
    QWaylandQtTextInputMethod. Written by hand on 2026-12-07, on Qt's own
    code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#inputMethodQuery

    Parameters
    ----------

    query : Qt.InputMethodQuery
      Passed on as its number.

    argument : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own. For 'ImTextAfterCursor' and 'ImTextBeforeCursor', a valid one
      is the number of letters.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it. An
      invalid one where no text input has the surface in focus, or the
      text input does not answer the query.

    Raises
    ------

    TypeException
      'query' is no Qt.InputMethodQuery or 'argument' no QVariant.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant
    if not isinstance(query, Qt.InputMethodQuery):
      raise TypeException('query', query, Qt.InputMethodQuery)
    if not isinstance(argument, QVariant):
      raise TypeException('argument', argument, QVariant)
    #  QVariant QWaylandInputMethodControl::inputMethodQuery(
    #      Qt::InputMethodQuery query, QVariant argument) const, by hand
    address = self.uglySide.call(
        'ritual_cute_input_method_control_input_method_query',
        query.value, self._valueOf(argument),
    )
    return QVariant._cuteOwning(address)

  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::setEnabled(bool enabled)':
    where it changes, emits 'enabledChanged' with it and
    'updateInputMethod' with 'Qt.InputMethodQuery.ImQueryInput'. Written by
    hand on 2026-12-07, on Qt's own code, copied into the ritual file with
    what the moc writes for the class on 2026-11-26.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.

    Raises
    ------

    TypeException
      'enabled' is no bool.
    """
    from worktoy.waitaminute import TypeException
    if not isinstance(enabled, bool):
      raise TypeException('enabled', enabled, bool)
    #  void QWaylandInputMethodControl::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl10setEnabledEb', enabled,
    )

  def setSurface(self, surface: QWaylandSurface) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::setSurface(
    QWaylandSurface *surface)': the control follows 'surface' from now on,
    and is enabled where a text input of the seat has it enabled, else
    not. Written by hand on 2026-12-07, on Qt's own code copied into the
    ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#setSurface

    Parameters
    ----------

    surface : QWaylandSurface
      Passed on as the address of its C++ object. No None: Qt's code reads
      the client of the surface at once.

    Raises
    ------

    TypeException
      'surface' is no QWaylandSurface.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, QWaylandSurface):
      raise TypeException('surface', surface, QWaylandSurface)
    #  void QWaylandInputMethodControl::setSurface(QWaylandSurface
    #      *surface), by hand
    done = self.uglySide.call(
        'ritual_cute_input_method_control_set_surface',
        self._addressOf(surface),
    )
    if not done:
      raise RuntimeError(
          "'QWaylandInputMethodControl.setSurface' reached C++ with no "
          "surface, and did nothing.")

  def surfaceDisabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::surfaceDisabled(
    QWaylandSurface *surface)', which Qt runs itself when a text input
    turns off for a surface: where 'surface' is the surface of the
    control, the control is disabled. C++ marks it 'private'; cutienator
    takes it all the same. Written by hand on 2026-12-07, on Qt's own code,
    copied into the ritual file with what the moc writes for the class on
    2026-11-26.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#surfaceDisabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object, which Qt only compares.

    Raises
    ------

    TypeException
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandInputMethodControl::surfaceDisabled(QWaylandSurface
    #      *surface)
    self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl15surfaceDisabledEP15QWayland'
        'Surface',
        self._addressOf(surface),
    )

  def surfaceEnabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::surfaceEnabled(
    QWaylandSurface *surface)', which Qt runs itself when a text input
    turns on for a surface: where 'surface' is the surface of the control,
    the control is enabled. C++ marks it 'private'; cutienator takes it
    all the same. Written by hand on 2026-12-07, on Qt's own code, copied
    into the ritual file with what the moc writes for the class on
    2026-11-26.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#surfaceEnabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object, which Qt only compares.

    Raises
    ------

    TypeException
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandInputMethodControl::surfaceEnabled(QWaylandSurface
    #      *surface)
    self.uglySide.call(
        'ritual_ZN26QWaylandInputMethodControl14surfaceEnabledEP15QWayland'
        'Surface',
        self._addressOf(surface),
    )

  def updateTextInput(self) -> None:
    """
    Calls Qt's 'void QWaylandInputMethodControl::updateTextInput()': where
    the client of the surface uses the protocol of QWaylandTextInput and
    the seat has one, connects its 'surfaceEnabled', 'surfaceDisabled' and
    'updateInputMethod' to the control, each once, as Qt does when such a
    client binds its text input. Written by hand on 2026-12-07, on Qt's
    own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandinputmethodcontrol.html#updateTextInput

    Qt's library makes the same connections with its own functions, which
    it keeps to itself, and makes them again each time a client enables
    the text input; 'Qt::UniqueConnection' cannot tell those from the
    copies. So a signal that reaches the control already, by Qt's
    connection or an earlier call's, is left as it is, and one that does
    not is connected: each stays connected once, as in C++. Where Qt's
    library connects a signal only after this call did, at the client's
    next enable, the control hears it twice.
    """
    #  void QWaylandInputMethodControl::updateTextInput(), by hand
    self.uglySide.call(
        'ritual_cute_input_method_control_update_text_input',
    )
