"""
QWaylandQtTextInputMethod binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandqttextinputmethod.h, Qt 6.12.0. Changes made
#  here are lost, save '__init__', '_waylandWholeNumber', 'add',
#  'focusSurfaceDestroyed', 'focusedSurface', 'inputMethodQuery',
#  'interface', 'interfaceName', 'isSurfaceEnabled',
#  'sendInputDirectionChanged', 'sendInputMethodEvent', 'sendKeyEvent',
#  'sendKeyboardRectangleChanged', 'sendLocaleChanged',
#  'sendVisibleChanged', 'setFocus', written by hand on 2026-12-06, and
#  'surfaceDisabled', 'surfaceEnabled', 'tr', 'updateInputMethod', written
#  by hand on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QWaylandQtTextInputMethod(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandQtTextInputMethod: a plain Python object
  standing in front of one C++ QWaylandQtTextInputMethod.

  What exists
  -----------

  Every function of Qt's QWaylandQtTextInputMethod that has a ritual and that
  Python can call so far, 21 names in all: 'metaObject', 'd_func',
  '__init__', 'add', 'focusSurfaceDestroyed', 'focusedSurface',
  'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
  'sendInputDirectionChanged', 'sendInputMethodEvent', 'sendKeyEvent',
  'sendKeyboardRectangleChanged', 'sendLocaleChanged', 'sendVisibleChanged',
  'setFocus', 'surfaceDisabled', 'surfaceEnabled', 'tr',
  'updateInputMethod'. One is made from Python by
  'QWaylandQtTextInputMethod(container, compositor)', or comes out of a
  function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtTextInputMethod::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QWaylandQtTextInputMethod::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandQtTextInputMethodPrivate
    *QWaylandQtTextInputMethod::d_func() const': takes in Python what
    'QWaylandQtTextInputMethodPrivate *QWaylandQtTextInputMethod::d_func()'
    takes.
  - Qt's 'QWaylandQtTextInputMethod::~QWaylandQtTextInputMethod()': the
    destructor: Python never removes a C++ QWaylandQtTextInputMethod.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap. 15 more, which Qt's
  library has no name for and whose code in Qt's source does not compile
  apart from its file as copied, have rituals written by hand, and so have
  4 more, the 3 functions emitting the signals and 'tr', which moc writes
  on the meta-object Qt's library keeps to itself; see 'What to expect'.

  What to expect
  --------------

  - The C++ QWaylandQtTextInputMethod is made at once by
    'QWaylandQtTextInputMethod(container, compositor)', as C++ makes it.
  - A wrong argument is refused in Python, with 'DispatchException', or with
    'TypeError', 'TypeException', 'ValueError' or 'OverflowError' in a
    function written by hand, and never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++. Not taken, written by hand: the event of 'sendKeyEvent'
    and of 'sendInputMethodEvent' and the client of 'add', which Qt reads.
  - Python never removes the C++ QWaylandQtTextInputMethod.
  - Written by hand on 2026-12-06: '__init__', 'add',
    'focusSurfaceDestroyed', 'focusedSurface', 'inputMethodQuery',
    'interface', 'interfaceName', 'isSurfaceEnabled',
    'sendInputDirectionChanged', 'sendInputMethodEvent', 'sendKeyEvent',
    'sendKeyboardRectangleChanged', 'sendLocaleChanged',
    'sendVisibleChanged' and 'setFocus', each called as Qt's function is,
    on a ritual running Qt's own code of the class, which the ritual file
    holds, copied from Qt's source with what moc writes for its header.
    They work on an object Qt made as on one Python made. A C++ object made
    by 'QWaylandQtTextInputMethod(container, compositor)' has a meta-object
    of its own beside the one in Qt's library: 'qobject_cast' in Qt's
    library, as 'QWaylandQtTextInputMethod::findIn' there, does not take
    it, so Qt's own QWaylandInputMethodControl does not find it, and Qt's
    QWaylandQtTextInputMethodManager makes one more for the seat when a
    client asks it for one.
  - Written by hand on 2026-12-07: 'surfaceDisabled', 'surfaceEnabled',
    'tr' and 'updateInputMethod', on the functions moc writes for them,
    which the ritual file holds. The first three emit their signals,
    through 'emit' of the signal, as
    'textInputMethod.surfaceEnabled.emit(surface)', of an object Qt made
    as of one Python made: the signals have the same numbers in both
    meta-objects. 'updateInputMethod' takes a member of
    Qt.InputMethodQuery or a join of them, no int. 'tr' translates in the
    context 'QWaylandQtTextInputMethod', the same in both; text with a
    zero character in it is refused with 'ValueError', since C's text
    ends there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtTextInputMethod'
  #  The signals Qt declares in QWaylandQtTextInputMethod, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('updateInputMethod', 'surfaceEnabled', 'surfaceDisabled')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandQtTextInputMethod::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtTextInputMethod::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QWaylandQtTextInputMethod10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @staticmethod
  def _waylandWholeNumber(name: str, value: int, low: int, high: int) -> int:
    """
    Gives a whole number for a ritual of the class, for the argument
    named 'name', after checking it fits the type of C++ it is passed on
    as, from 'low' to 'high'. Written by hand: 'ctypes' cuts a number too
    large without a word, and takes a bool as a number.

    Raises
    ------

    TypeError
      'value' is no whole number, or is a bool.

    OverflowError
      'value' is less than 'low' or more than 'high'.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      from worktoy.waitaminute import TypeException
      raise TypeException(name, value, int)
    if not low <= value <= high:
      infoSpec = """Qt's QWaylandQtTextInputMethod takes for '%s' a whole
      number from %d to %d, not %d."""
      info = infoSpec % (name, low, high, value)
      raise OverflowError(' '.join(info.split()))
    return int(value)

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

  def __init__(
      self,
      container: Optional[QWaylandObject],
      compositor: Optional[QWaylandCompositor],
  ) -> None:
    """
    Makes a C++ QWaylandQtTextInputMethod by Qt's
    'QWaylandQtTextInputMethod::QWaylandQtTextInputMethod(QWaylandObject
    *container, QWaylandCompositor *compositor)'. Written by hand: Qt's
    library has no name for the constructor, so its ritual runs Qt's own
    code of the class, copied into the ritual file with what moc writes for
    its header. The object is made at once, as C++ makes it: Qt's code
    connects it to the application's input method and posts the event that
    adds it to 'container'.

    The C++ object is of the class as the ritual file has it, with a
    meta-object of its own beside the one in Qt's library: 'qobject_cast'
    in Qt's library, as 'QWaylandQtTextInputMethod::findIn' there, does not
    take it, so Qt's own QWaylandInputMethodControl does not find it, and
    Qt's QWaylandQtTextInputMethodManager makes one more for the seat when
    a client asks it for one. Every function of the class works on it as
    on one Qt made.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html

    Parameters
    ----------

    container : Optional[QWaylandObject]
      What the extension is added to, as a QWaylandSeat: passed on as the
      address of its C++ object. None is passed on as no object; Qt then
      warns at the first round of its loop and adds the extension nowhere.

    compositor : Optional[QWaylandCompositor]
      The compositor, passed on as the address of its C++ object. None is
      passed on as no object; 'sendInputMethodEvent' then sends nothing.

    Raises
    ------

    TypeError
      'container' is no QWaylandObject or 'compositor' no
      QWaylandCompositor, and neither is None.
    """
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QWaylandCompositor, QWaylandObject
    if not isinstance(container, (QWaylandObject, type(None))):
      raise TypeException('container', container, QWaylandObject)
    if not isinstance(compositor, (QWaylandCompositor, type(None))):
      raise TypeException('compositor', compositor, QWaylandCompositor)
    #  QWaylandQtTextInputMethod::QWaylandQtTextInputMethod(QWaylandObject
    #      *container, QWaylandCompositor *compositor)
    self._noteCreation(
        QWaylandQtTextInputMethod, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_cute_qt_text_input_method_new',
            CuteMixin._addressOf(container),
            CuteMixin._addressOf(compositor),
        ))
    self._getUglySide()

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
    Calls Qt's 'QWaylandQtTextInputMethodPrivate
    *QWaylandQtTextInputMethod::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWaylandQtTextInputMethodPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QWaylandQtTextInputMethodPrivate *QWaylandQtTextInputMethod::d_func()
    return self.uglySide.call(
        'ritual_ZN25QWaylandQtTextInputMethod6d_funcEv',
    )

  def add(self, client: int, id: int, version: int) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::add(::wl_client *client,
    uint32_t id, int version)': makes the Wayland resource of the
    protocol for a client. Written by hand, on a ritual running Qt's own
    code of the function, copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#add

    Parameters
    ----------

    client : int
      The address of a 'wl_client', which no cute class stands for, as a
      number, as 'QWaylandClient.client' gives it. Qt reads the client
      at once, so no address of none is taken.

    id : int
      The id of the new resource, a whole number of 32 bits without sign:
      the one the client's request named. An id the client's table of
      objects cannot take, as one past the next free one, leaves Qt's code
      with no resource, which ends the program, as in C++.

    version : int
      The version of the protocol, a whole number of C++'s 'int'.

    Raises
    ------

    TypeError
      An argument is no whole number or is a bool, or 'client' is None.

    ValueError
      'client' is 0, the address of no client.

    OverflowError
      A number does not fit the type of C++ it is passed on as.
    """
    #  void QWaylandQtTextInputMethod::add(::wl_client *client, uint32_t
    #      id, int version)
    import ctypes
    if client is None:
      raise TypeError(
          "Qt's 'QWaylandQtTextInputMethod::add' reads the client at once "
          "and takes no address of none in the place of 'client'.")
    address = self._waylandWholeNumber(
        'client', client, 0, 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1)
    if not address:
      raise ValueError(
          "Qt's 'QWaylandQtTextInputMethod::add' reads the client at once "
          "and takes no address 0 in the place of 'client'.")
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_add',
        address,
        self._waylandWholeNumber('id', id, 0, 2 ** 32 - 1),
        self._waylandWholeNumber('version', version, -2 ** 31, 2 ** 31 - 1),
    )

  def focusSurfaceDestroyed(self) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::focusSurfaceDestroyed()',
    the private slot Qt runs when the surface in focus goes: it forgets
    the surface in focus and its client. Written by hand, on a ritual
    running Qt's own code of the function, copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html
    """
    #  void QWaylandQtTextInputMethod::focusSurfaceDestroyed()
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_focus_surface_destroyed',
    )

  def focusedSurface(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandQtTextInputMethod::focusedSurface()
    const'. Written by hand, on a ritual running Qt's own code of the
    function, copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#focusedSurface

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandSurface *QWaylandQtTextInputMethod::focusedSurface() const
    address = self.uglySide.call(
        'ritual_cute_qt_text_input_method_focused_surface',
    )
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def inputMethodQuery(
      self,
      property: Qt.InputMethodQuery,
      argument: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant
    QWaylandQtTextInputMethod::inputMethodQuery(Qt::InputMethodQuery
    property, QVariant argument) const': what the client last told of its
    text, its cursor, its hints and its language. Written by hand, on a
    ritual running Qt's own code of the function, copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#inputMethodQuery

    Parameters
    ----------

    property : Qt.InputMethodQuery
      Passed on as its number. A query Qt's code does not answer gives an
      invalid QVariant.

    argument : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own. For 'ImTextAfterCursor' and 'ImTextBeforeCursor', a valid one
      is the number of letters.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      'property' is no Qt.InputMethodQuery or 'argument' no QVariant.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant, Qt
    if not isinstance(property, Qt.InputMethodQuery):
      raise TypeException('property', property, Qt.InputMethodQuery)
    if not isinstance(argument, QVariant):
      raise TypeException('argument', argument, QVariant)
    #  QVariant QWaylandQtTextInputMethod::inputMethodQuery(
    #      Qt::InputMethodQuery property, QVariant argument) const
    address = self.uglySide.call(
        'ritual_cute_qt_text_input_method_input_method_query',
        property.value, self._valueOf(argument),
    )
    return QVariant._cuteOwning(address)

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface
    *QWaylandQtTextInputMethod::interface()': the Wayland protocol's own
    description of the interface 'qt_text_input_method_v1'. Written by
    hand, on a ritual running Qt's own code of the function, copied into
    the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a number;
      None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandQtTextInputMethod::interface()
    from ..occult import Rituals
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_cute_qt_text_input_method_interface',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandQtTextInputMethod::interfaceName()':
    the name of the Wayland interface, 'qt_text_input_method_v1'. Written
    by hand, on a ritual running Qt's own code of the function, copied
    into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandQtTextInputMethod::interfaceName()
    from ..occult import Rituals
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_cute_qt_text_input_method_interface_name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isSurfaceEnabled(self, surface: Optional[QWaylandSurface]) -> bool:
    """
    Calls Qt's 'bool QWaylandQtTextInputMethod::isSurfaceEnabled(
    QWaylandSurface *surface) const': whether a client turned the input
    method on for the surface. Written by hand, on a ritual running Qt's
    own code of the function, copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#isSurfaceEnabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object, which Qt only compares.

    Returns
    -------

    bool
      What Qt gave back.

    Raises
    ------

    TypeError
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface)
    #  bool QWaylandQtTextInputMethod::isSurfaceEnabled(QWaylandSurface
    #      *surface) const
    return self.uglySide.call(
        'ritual_cute_qt_text_input_method_is_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  def sendInputDirectionChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::sendInputDirectionChanged()',
    the private slot Qt runs when the application's input method changes
    its direction of text: it tells the client in focus. Written by hand,
    on a ritual running Qt's own code of the function, copied into the
    ritual file. With no client in focus it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html
    """
    #  void QWaylandQtTextInputMethod::sendInputDirectionChanged()
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_input_direction_changed',
    )

  def sendInputMethodEvent(self, event: QInputMethodEvent) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::sendInputMethodEvent(
    QInputMethodEvent *event)': sends the event to the client in focus and
    waits for the client to say it has it, at most the milliseconds of
    the environment variable QT_WAYLAND_QTTEXTINPUTMETHOD_TIMEOUT (1000
    when it is not set), running Qt's events meanwhile; then emits
    'updateInputMethod' with what the client changed. Written by hand, on
    a ritual running Qt's own code of the function, copied into the ritual
    file. With no client in focus or no compositor it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html

    Parameters
    ----------

    event : QInputMethodEvent
      Passed on as the address of its C++ object, which Qt reads during
      the call only: it stays Python's own. No None: Qt reads the event.

    Raises
    ------

    TypeError
      'event' is no QInputMethodEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QInputMethodEvent
    if not isinstance(event, QInputMethodEvent):
      raise TypeException('event', event, QInputMethodEvent)
    #  void QWaylandQtTextInputMethod::sendInputMethodEvent(
    #      QInputMethodEvent *event)
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_input_method_event',
        self._valueOf(event),
    )

  def sendKeyEvent(self, event: QKeyEvent) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::sendKeyEvent(QKeyEvent
    *event)': sends the key to the client in focus. Written by hand, on a
    ritual running Qt's own code of the function, copied into the ritual
    file. With no client in focus it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html

    Parameters
    ----------

    event : QKeyEvent
      Passed on as the address of its C++ object, which Qt reads during
      the call only: it stays Python's own. No None: Qt reads the event.

    Raises
    ------

    TypeError
      'event' is no QKeyEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QKeyEvent
    if not isinstance(event, QKeyEvent):
      raise TypeException('event', event, QKeyEvent)
    #  void QWaylandQtTextInputMethod::sendKeyEvent(QKeyEvent *event)
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_key_event',
        self._valueOf(event),
    )

  def sendKeyboardRectangleChanged(self) -> None:
    """
    Calls Qt's 'void
    QWaylandQtTextInputMethod::sendKeyboardRectangleChanged()', the private
    slot Qt runs when the application's input method moves its keyboard:
    it tells the client in focus where it is. Written by hand, on a ritual
    running Qt's own code of the function, copied into the ritual file.
    With no client in focus it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html
    """
    #  void QWaylandQtTextInputMethod::sendKeyboardRectangleChanged()
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_keyboard_rectangle_changed',
    )

  def sendLocaleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::sendLocaleChanged()', the
    private slot Qt runs when the application's input method changes its
    language: it tells the client in focus. Written by hand, on a ritual
    running Qt's own code of the function, copied into the ritual file.
    With no client in focus it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html
    """
    #  void QWaylandQtTextInputMethod::sendLocaleChanged()
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_locale_changed',
    )

  def sendVisibleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::sendVisibleChanged()', the
    private slot Qt runs when the application's input method shows or
    hides its panel: it tells the client in focus. Written by hand, on a
    ritual running Qt's own code of the function, copied into the ritual
    file. With no client in focus it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html
    """
    #  void QWaylandQtTextInputMethod::sendVisibleChanged()
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_send_visible_changed',
    )

  def setFocus(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::setFocus(QWaylandSurface
    *surface)': gives the surface the focus of the input method. Qt tells
    the client that had it that it lost it, and the client of the surface,
    when it bound the protocol, that it has it. Written by hand, on a
    ritual running Qt's own code of the function, copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#setFocus

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object: no surface has the focus then.

    Raises
    ------

    TypeError
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface)
    #  void QWaylandQtTextInputMethod::setFocus(QWaylandSurface *surface)
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_set_focus',
        CuteMixin._addressOf(surface),
    )

  def surfaceDisabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::surfaceDisabled(
    QWaylandSurface *surface)', the function emitting the signal, which
    Qt's code emits when a client turns the text input method off for its
    surface. Written by hand on 2026-12-07: Qt's library keeps the
    function to itself, so the ritual runs the one moc writes for it,
    copied into the ritual file. It emits the signal of a text input
    method Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInputMethod.surfaceDisabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#surfaceDisabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Handed to each function connected, as the address of its C++ object.
      None is handed on as no object, as C++ lets one emit it.

    Raises
    ------

    TypeException
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandQtTextInputMethod::surfaceDisabled(QWaylandSurface
    #      *surface), by hand
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_surface_disabled',
        CuteMixin._addressOf(surface),
    )

  def surfaceEnabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::surfaceEnabled(
    QWaylandSurface *surface)', the function emitting the signal, which
    Qt's code emits when a client turns the text input method on for its
    surface. Written by hand on 2026-12-07: Qt's library keeps the
    function to itself, so the ritual runs the one moc writes for it,
    copied into the ritual file. It emits the signal of a text input
    method Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInputMethod.surfaceEnabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#surfaceEnabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Handed to each function connected, as the address of its C++ object.
      None is handed on as no object, as C++ lets one emit it.

    Raises
    ------

    TypeException
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandQtTextInputMethod::surfaceEnabled(QWaylandSurface
    #      *surface), by hand
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  @staticmethod
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWaylandQtTextInputMethod::tr(const char *s, const
    char *c, int n)': the translation of 's' in the context
    'QWaylandQtTextInputMethod', by the translators installed in the
    application, or 's' itself where none has one. Written by hand on
    2026-12-07: Qt's library keeps the meta-object of the class to itself,
    which 'tr' asks, so the ritual asks the one moc writes for it, copied
    into the ritual file; the name of the class, the context, is the same
    in both.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#tr

    Parameters
    ----------

    s : Optional[str]
      The text to translate, passed on as its bytes of UTF-8. None is
      passed on as no text, which Qt translates to ''.

    c : Optional[str]
      The words telling apart two texts alike, passed on as its bytes of
      UTF-8. None is passed on as no text. May be left out, as in Qt: it is
      then None.

    n : int
      The number the translation is chosen for, which takes the place of
      each '%n' in it, an 'int'. May be left out, as in Qt: it is then -1,
      no number.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    TypeException
      's' or 'c' is neither a str nor None, or 'n' is no int.

    ValueError
      's' or 'c' holds a zero character, where C's text would end.

    OverflowError
      'n' is too large for an 'int' of C++.
    """
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    NoneType = type(None)
    for name, value in (('s', s), ('c', c)):
      if not isinstance(value, (str, NoneType)):
        raise TypeException(name, value, str, NoneType)
      if value is not None and '\x00' in value:
        raise ValueError(
            "'%s' is text as C has it, which ends at the first zero "
            "character, and %r holds one." % (name, value))
    if not isinstance(n, int):
      raise TypeException('n', n, int)
    if not -2 ** 31 <= n < 2 ** 31:
      raise OverflowError(
          "'n' is an 'int', from -2147483648 to 2147483647, but %d was "
          "given." % n)
    #  QString QWaylandQtTextInputMethod::tr(const char *s, const char *c,
    #      int n), by hand
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_qt_text_input_method_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), int(n),
    )

  def updateInputMethod(self, queries: Qt.InputMethodQueries) -> None:
    """
    Calls Qt's 'void QWaylandQtTextInputMethod::updateInputMethod(
    Qt::InputMethodQueries queries)', the function emitting the signal,
    which Qt's code emits when the client in focus tells of a change of
    its text, its cursor, its hints or its language, with the queries
    whose answers changed. Written by hand on 2026-12-07: Qt's library
    keeps the function to itself, so the ritual runs the one moc writes for
    it, copied into the ritual file. It emits the signal of a text input
    method Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInputMethod.updateInputMethod.emit(Qt.InputMethodQuery.ImHints)';
    its 'connect' takes a function, which is handed the queries.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqttextinputmethod.html#updateInputMethod

    Parameters
    ----------

    queries : Qt.InputMethodQueries
      A member of Qt.InputMethodQuery or a join of members, as
      'ImCursorPosition | ImSurroundingText', passed on as its number. No
      int, as in C++.

    Raises
    ------

    TypeException
      'queries' is no member or join of members of Qt.InputMethodQuery.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import Qt
    if not isinstance(queries, Qt.InputMethodQueries):
      raise TypeException('queries', queries, Qt.InputMethodQueries)
    #  void QWaylandQtTextInputMethod::updateInputMethod(
    #      Qt::InputMethodQueries queries), by hand
    self.uglySide.call(
        'ritual_cute_qt_text_input_method_update_input_method',
        queries.value,
    )
