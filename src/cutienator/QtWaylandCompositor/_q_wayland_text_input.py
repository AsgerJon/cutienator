"""
QWaylandTextInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandtextinput.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', 'add', 'focus', 'focusSurfaceDestroyed',
#  'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
#  'sendInputMethodEvent', 'sendInputPanelState', 'sendKeyEvent',
#  'sendLocale', 'sendModifiersMap', 'sendTextDirection', 'setFocus',
#  written by hand on 2026-12-06, and 'surfaceDisabled', 'surfaceEnabled',
#  'tr', 'updateInputMethod', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QWaylandTextInput(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandTextInput: a plain Python object standing in
  front of one C++ QWaylandTextInput.

  What exists
  -----------

  Every function of Qt's QWaylandTextInput that has a ritual and that Python
  can call so far, 20 names in all: 'metaObject', 'd_func', 'add', 'focus',
  'focusSurfaceDestroyed', 'inputMethodQuery', 'interface',
  'interfaceName', 'isSurfaceEnabled', 'sendInputMethodEvent',
  'sendInputPanelState', 'sendKeyEvent', 'sendLocale', 'sendModifiersMap',
  'sendTextDirection', 'setFocus', 'surfaceDisabled', 'surfaceEnabled',
  'tr', 'updateInputMethod'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandTextInput::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWaylandTextInput::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandTextInputPrivate *QWaylandTextInput::d_func() const':
    takes in Python what 'QWaylandTextInputPrivate
    *QWaylandTextInput::d_func()' takes.
  - Qt's 'QWaylandTextInput::~QWaylandTextInput()': the destructor: Python
    never removes a C++ QWaylandTextInput.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap. 15 more, which Qt's
  library has no name for and whose code in Qt's source does not compile
  apart from its file as copied, have rituals written by hand, and so have
  4 more, the 3 functions emitting the signals and 'tr', which moc writes
  on the meta-object Qt's library keeps to itself; see 'What to expect'.

  What to expect
  --------------

  - The C++ QWaylandTextInput Python makes is made at once by
    'QWaylandTextInput(container, compositor)', as in C++: its constructor
    connects the input method of the QGuiApplication, which has to be
    there, and posts the event by which it adds itself to its container.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandTextInput.
  - '__init__', 'add', 'focus', 'focusSurfaceDestroyed',
    'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
    'sendInputMethodEvent', 'sendInputPanelState', 'sendKeyEvent',
    'sendLocale', 'sendModifiersMap', 'sendTextDirection' and 'setFocus'
    are written by hand, called as C++ calls them, as
    'textInput.setFocus(surface)'. Qt's library keeps the whole class to
    itself, so their rituals stand on Qt's own code, copied into the ritual
    file with what the moc of Qt writes for the class, over the functions
    of QWaylandTextInputPrivate, which Qt's library offers. A wrong
    argument is refused with 'TypeException', a number too large for its
    type of C++ with 'OverflowError'. None is refused for the event of
    'sendInputMethodEvent' and 'sendKeyEvent', and for the client of
    'add', which Qt reads at once. 'sendModifiersMap' takes bytes too, and
    raises 'RuntimeError' when no client has the focus, where Qt's code
    would read a client that is not there; 'setFocus' raises it for a
    text input made with no compositor, where Qt's code would read the
    compositor to tell a client, and 'add' raises 'ValueError' where
    libwayland makes no object under the number, which Qt's code reads.
  - A QWaylandTextInput Python makes has the meta-object of that copy, a
    second one: Qt's own code looking for the text input of a seat, by
    'qobject_cast' as 'QWaylandTextInput::findIn' does, finds none made by
    Python. One Qt made, as 'QWaylandTextInputManager' makes one for each
    seat, has Qt's own.
  - 'surfaceDisabled', 'surfaceEnabled', 'tr' and 'updateInputMethod' are
    written by hand on 2026-12-07, on the functions moc writes for them,
    copied into the ritual file. The first three emit their signals,
    through 'emit' of the signal, as
    'textInput.surfaceEnabled.emit(surface)', of a text input Qt made as
    of one Python made: the signals have the same numbers in both
    meta-objects. 'updateInputMethod' takes a member of
    Qt.InputMethodQuery or a join of them, no int. 'tr' translates in the
    context 'QWaylandTextInput', the same in both; text with a zero
    character in it is refused with 'ValueError', since C's text ends
    there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandTextInput'
  #  The signals Qt declares in QWaylandTextInput, by name; 'MetaCute' makes
  #  each a 'Signal'.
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
    Calls Qt's 'const QMetaObject *QWaylandTextInput::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandTextInput::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QWaylandTextInput10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    Calls Qt's 'QWaylandTextInput::QWaylandTextInput(QWaylandObject
    *container, QWaylandCompositor *compositor)', at once, as C++ does: the
    constructor connects the text input to the input method of the
    application and posts the event by which it adds itself to 'container'
    once the event loop runs. Written by hand on 2026-12-06: Qt's library
    keeps the whole class to itself, so the ritual makes it of Qt's own
    code, copied into the ritual file with what the moc of Qt writes for
    it.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html

    The meta-object of a text input made here is that copy, a second one
    beside the one Qt's library keeps. Its signals and functions are Qt's,
    but Qt's own code looking for the text input of a seat, as
    'QWaylandTextInput::findIn' does for 'QWaylandTextInputManager' and
    'QWaylandInputMethodControl', finds none made here: 'qobject_cast'
    between the two meta-objects does not match.

    Parameters
    ----------

    container : Optional[QWaylandObject]
      What the text input is added to, as a QWaylandSeat: passed on as the
      address of its C++ object. None is passed on as no object: the text
      input then takes its parent as its container, if that is a
      QWaylandObject, as in C++.

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object, as in C++; 'setFocus' then raises where Qt's code would ask
      the compositor for a serial number to tell a client of the focus.

    Raises
    ------

    TypeException
      'container' is no QWaylandObject and not None, or 'compositor' no
      QWaylandCompositor and not None.

    RuntimeError
      The application is no QGuiApplication, or there is none: Qt's
      constructor connects the input method of the QGuiApplication, and
      would read one that is not there. Nothing is made.
    """
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QWaylandCompositor, QWaylandObject
    NoneType = type(None)
    if not isinstance(container, (QWaylandObject, NoneType)):
      raise TypeException('container', container, QWaylandObject, NoneType)
    if not isinstance(compositor, (QWaylandCompositor, NoneType)):
      raise TypeException(
          'compositor', compositor, QWaylandCompositor, NoneType)

    def create() -> int:
      """Makes the C++ object, or raises where the ritual made none."""
      #  QWaylandTextInput::QWaylandTextInput(QWaylandObject *container,
      #      QWaylandCompositor *compositor), by hand
      address = Rituals.callFrom(
          'QtWaylandCompositor', 'ritual_cute_text_input_new',
          CuteMixin._addressOf(container), CuteMixin._addressOf(compositor),
      )
      if not address:
        raise RuntimeError(
            "Qt's 'QWaylandTextInput::QWaylandTextInput' connects the "
            "input method of the QGuiApplication, and there is none: make "
            "a QGuiApplication first.")
      return address

    self._noteCreation(QWaylandTextInput, create)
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
    Calls Qt's 'QWaylandTextInputPrivate *QWaylandTextInput::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWaylandTextInputPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QWaylandTextInputPrivate *QWaylandTextInput::d_func()
    return self.uglySide.call('ritual_ZN17QWaylandTextInput6d_funcEv')

  def add(self, client: int, id: int, version: int) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::add(::wl_client *client, uint32_t
    id, int version)': binds the Wayland client 'client' to the text input,
    as the Wayland object of number 'id'. Written by hand on 2026-12-06, on
    Qt's own code copied into the ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#add

    Parameters
    ----------

    client : int
      The address of a 'wl_client', which no cute class stands for, as a
      number, as 'QWaylandClient.client()' gives it. Qt reads the client at
      once, so no client, None or 0, is refused.

    id : int
      The number of the new Wayland object, from 0 to 4294967295, a
      'uint32_t': the one the client asked for, or 0 for one libwayland
      chooses.

    version : int
      The version of the protocol the client binds, an 'int'.

    Raises
    ------

    TypeException
      'client', 'id' or 'version' is no int.

    ValueError
      'client' is 0, no client. Or nothing was bound: the client names
      an object by 'id' already, which Qt's code asserts against in a
      debug build only, or libwayland took no new object under 'id', not
      the next number the client may ask for, and told the client so
      ('invalid new id'). Qt's code would read the object libwayland did
      not make.

    OverflowError
      'client' is no address, or 'id' or 'version' too large for the type
      of C++ it is.
    """
    import ctypes
    from worktoy.waitaminute import TypeException
    for name, value in (('client', client), ('id', id),
                        ('version', version)):
      if not isinstance(value, int):
        raise TypeException(name, value, int)
    most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    if not 0 <= client <= most:
      raise OverflowError(
          "'client' is the address of a 'wl_client', from 1 to %d, but %d "
          "was given." % (most, client))
    if not client:
      raise ValueError(
          "'QWaylandTextInput.add' needs a client: Qt reads the "
          "'wl_client' at once, and 0 is none.")
    if not 0 <= id <= 0xFFFFFFFF:
      raise OverflowError(
          "'id' is a 'uint32_t', from 0 to 4294967295, but %d was given."
          % id)
    if not -2 ** 31 <= version < 2 ** 31:
      raise OverflowError(
          "'version' is an 'int', from -2147483648 to 2147483647, but %d "
          "was given." % version)
    #  void QWaylandTextInput::add(::wl_client *client, uint32_t id, int
    #      version), by hand
    added = self.uglySide.call(
        'ritual_cute_text_input_add', int(client), int(id), int(version))
    if not added:
      raise ValueError(
          "'QWaylandTextInput.add' bound nothing: the client names an "
          "object by %d already, or libwayland took no new object under "
          "that number, which is not the next the client may ask for. "
          "0 has libwayland choose." % id)

  def focus(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandTextInput::focus() const'. Written
    by hand on 2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#focus

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for the surface that has the focus. None
      when no surface has it.
    """
    #  QWaylandSurface *QWaylandTextInput::focus() const, by hand
    address = self.uglySide.call('ritual_cute_text_input_focus')
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def focusSurfaceDestroyed(self, a0: Optional[int]) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::focusSurfaceDestroyed(void *a0)',
    which Qt calls itself when the Wayland resource of the surface that has
    the focus goes: the text input forgets the surface and its client. C++
    marks it 'private'; cutienator takes it all the same. Written by hand
    on 2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#focusSurfaceDestroyed

    Parameters
    ----------

    a0 : Optional[int]
      The address of the 'wl_resource' that went, as a number, or None for
      no address. Qt reads nothing of it.

    Raises
    ------

    TypeException
      'a0' is no int and not None.

    OverflowError
      'a0' is no address: below 0, or too large for an address here.
    """
    import ctypes
    from worktoy.waitaminute import TypeException
    if a0 is not None:
      if not isinstance(a0, int):
        raise TypeException('a0', a0, int, type(None))
      most = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
      if not 0 <= a0 <= most:
        raise OverflowError(
            "'a0' is an address, from 0 to %d, but %d was given."
            % (most, a0))
      a0 = int(a0)
    #  void QWaylandTextInput::focusSurfaceDestroyed(void *a0), by hand
    self.uglySide.call('ritual_cute_text_input_focus_surface_destroyed', a0)

  def inputMethodQuery(
      self,
      property: Qt.InputMethodQuery,
      argument: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QWaylandTextInput::inputMethodQuery(
    Qt::InputMethodQuery property, QVariant argument) const': what the
    client that has the focus last told of its text, its cursor, its hints
    and its language, for the input method. Written by hand on 2026-12-06,
    on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#inputMethodQuery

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

    TypeException
      'property' is no Qt.InputMethodQuery or 'argument' no QVariant.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant, Qt
    if not isinstance(property, Qt.InputMethodQuery):
      raise TypeException('property', property, Qt.InputMethodQuery)
    if not isinstance(argument, QVariant):
      raise TypeException('argument', argument, QVariant)
    #  QVariant QWaylandTextInput::inputMethodQuery(Qt::InputMethodQuery
    #      property, QVariant argument) const, by hand
    address = self.uglySide.call(
        'ritual_cute_text_input_input_method_query',
        property.value, CuteMixin._valueOf(argument),
    )
    return QVariant._cuteOwning(address)

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandTextInput::interface()':
    the Wayland protocol's own description of the interface
    'zwp_text_input_v2'. Written by hand on 2026-12-06, on Qt's own code
    copied into the ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a
      number; None when Qt gave back no address.
    """
    #  const struct wl_interface *QWaylandTextInput::interface(), by hand
    from ..occult import Rituals
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_interface')

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandTextInput::interfaceName()': the name of
    the Wayland interface, 'zwp_text_input_v2'. Written by hand on
    2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QWaylandTextInput::interfaceName(), by hand
    from ..occult import Rituals
    address = Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_interface_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isSurfaceEnabled(self, surface: Optional[QWaylandSurface]) -> bool:
    """
    Calls Qt's 'bool QWaylandTextInput::isSurfaceEnabled(QWaylandSurface
    *surface) const': whether a client turned the text input on for the
    surface. Written by hand on 2026-12-06, on Qt's own code copied into
    the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#isSurfaceEnabled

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

    TypeException
      'surface' is neither a QWaylandSurface nor None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  bool QWaylandTextInput::isSurfaceEnabled(QWaylandSurface *surface)
    #      const, by hand
    return self.uglySide.call(
        'ritual_cute_text_input_is_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  def sendInputMethodEvent(self, event: QInputMethodEvent) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendInputMethodEvent(
    QInputMethodEvent *event)': sends the text the event commits and its
    text being composed to the client that has the focus, and emits
    'updateInputMethod' with what changed. Written by hand on 2026-12-06,
    on Qt's own code copied into the ritual file. With no client in focus
    it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#sendInputMethodEvent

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
    #  void QWaylandTextInput::sendInputMethodEvent(QInputMethodEvent
    #      *event), by hand
    self.uglySide.call(
        'ritual_cute_text_input_send_input_method_event',
        CuteMixin._valueOf(event),
    )

  def sendInputPanelState(self) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendInputPanelState()', which Qt
    runs itself when the input method of the application shows, hides or
    moves its keyboard: it tells the client that has the focus whether the
    keyboard is shown, and where it covers the client's field. C++ marks
    it 'private'; cutienator takes it all the same. Written by hand on
    2026-12-06, on Qt's own code copied into the ritual file. With no
    client in focus it does nothing.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html
    """
    #  void QWaylandTextInput::sendInputPanelState(), by hand
    self.uglySide.call('ritual_cute_text_input_send_input_panel_state')

  def sendKeyEvent(self, event: QKeyEvent) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendKeyEvent(QKeyEvent *event)':
    sends the keys of the event, as the symbols of xkbcommon, to the client
    that has the focus. Written by hand on 2026-12-06, on Qt's own code
    copied into the ritual file. With no client in focus, or a Qt built
    without xkbcommon, it does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#sendKeyEvent

    Parameters
    ----------

    event : QKeyEvent
      Passed on as the address of its C++ object, which Qt reads during
      the call only: it stays Python's own. No None: Qt reads the event.

    Raises
    ------

    TypeException
      'event' is no QKeyEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QKeyEvent
    if not isinstance(event, QKeyEvent):
      raise TypeException('event', event, QKeyEvent)
    #  void QWaylandTextInput::sendKeyEvent(QKeyEvent *event), by hand
    self.uglySide.call(
        'ritual_cute_text_input_send_key_event', CuteMixin._valueOf(event))

  def sendLocale(self) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendLocale()', which Qt runs itself
    when the input method of the application changes its locale: it tells
    the client that has the focus the language, by its BCP 47 name. C++
    marks it 'private'; cutienator takes it all the same. Written by hand
    on 2026-12-06, on Qt's own code copied into the ritual file. With no
    client in focus it does nothing.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html
    """
    #  void QWaylandTextInput::sendLocale(), by hand
    self.uglySide.call('ritual_cute_text_input_send_locale')

  def sendModifiersMap(self, modifiersMap: QByteArray) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendModifiersMap(const QByteArray
    &modifiersMap)': the names of the modifiers, each ended by a zero
    byte, as b'Shift\\x00Control\\x00Mod1\\x00Mod4\\x00'. The text input
    takes the place of each of the four names xkbcommon gives the Shift,
    Control, Alt and Meta keys as the bit of that modifier in the keys it
    sends after, and sends the map to the client that has the focus.
    Written by hand on 2026-12-06, on Qt's own code copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#sendModifiersMap

    Parameters
    ----------

    modifiersMap : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own. bytes and a bytearray are taken too, as the QByteArray
      C++ would make of them.

    Raises
    ------

    TypeException
      'modifiersMap' is no QByteArray, bytes or bytearray.

    RuntimeError
      No client has the focus. Qt's code sends the map to the client in
      focus without asking whether there is one, and would read an object
      that is not there; nothing is done, the bits of the modifiers stay
      as they were.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QByteArray
    if isinstance(modifiersMap, (bytes, bytearray)):
      modifiersMap = QByteArray(bytes(modifiersMap))
    if not isinstance(modifiersMap, QByteArray):
      raise TypeException(
          'modifiersMap', modifiersMap, QByteArray, bytes, bytearray)
    #  void QWaylandTextInput::sendModifiersMap(const QByteArray
    #      &modifiersMap), by hand
    sent = self.uglySide.call(
        'ritual_cute_text_input_send_modifiers_map',
        CuteMixin._valueOf(modifiersMap),
    )
    if not sent:
      raise RuntimeError(
          "Qt's 'QWaylandTextInput::sendModifiersMap' sends the map to the "
          "client that has the focus, and none has it: give the focus to a "
          "surface of a client bound by 'add' first, by 'setFocus'.")

  def sendTextDirection(self) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::sendTextDirection()', which Qt runs
    itself when the input method of the application changes its direction
    of text: it tells the client that has the focus. C++ marks it
    'private'; cutienator takes it all the same. Written by hand on
    2026-12-06, on Qt's own code copied into the ritual file. With no
    client in focus it does nothing.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html
    """
    #  void QWaylandTextInput::sendTextDirection(), by hand
    self.uglySide.call('ritual_cute_text_input_send_text_direction')

  def setFocus(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::setFocus(QWaylandSurface
    *surface)': gives the focus to the surface. The client that had it is
    told it lost it; the client of the surface, if it has bound the text
    input, is told it has it, with the state of the keyboard, the language
    and the direction of text, and the keyboard is shown if the client
    asked for it. Written by hand on 2026-12-06, on Qt's own code copied
    into the ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#setFocus

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object: no surface has the focus after.

    Raises
    ------

    TypeException
      'surface' is neither a QWaylandSurface nor None.

    RuntimeError
      The text input was made with no compositor, and a client would be
      told it loses the focus or gets it: Qt's code asks the compositor
      for the serial number of that without asking whether there is one,
      and would read an object that is not there. Nothing is done.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandTextInput::setFocus(QWaylandSurface *surface), by hand
    done = self.uglySide.call(
        'ritual_cute_text_input_set_focus', CuteMixin._addressOf(surface))
    if not done:
      raise RuntimeError(
          "Qt's 'QWaylandTextInput::setFocus' asks the compositor of the "
          "text input for a serial number to tell a client of the focus, "
          "and this one was made with none: make it with its "
          "QWaylandCompositor.")

  def surfaceDisabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::surfaceDisabled(QWaylandSurface
    *surface)', the function emitting the signal, which Qt's code emits
    when a client turns the text input off for its surface. Written by
    hand on 2026-12-07: Qt's library keeps the function to itself, so the
    ritual runs the one moc writes for it, copied into the ritual file. It
    emits the signal of a text input Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.surfaceDisabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#surfaceDisabled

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
    #  void QWaylandTextInput::surfaceDisabled(QWaylandSurface *surface), by
    #      hand
    self.uglySide.call(
        'ritual_cute_text_input_surface_disabled',
        CuteMixin._addressOf(surface),
    )

  def surfaceEnabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::surfaceEnabled(QWaylandSurface
    *surface)', the function emitting the signal, which Qt's code emits
    when a client turns the text input on for its surface. Written by hand
    on 2026-12-07: Qt's library keeps the function to itself, so the
    ritual runs the one moc writes for it, copied into the ritual file. It
    emits the signal of a text input Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.surfaceEnabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#surfaceEnabled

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
    #  void QWaylandTextInput::surfaceEnabled(QWaylandSurface *surface), by
    #      hand
    self.uglySide.call(
        'ritual_cute_text_input_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  @staticmethod
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWaylandTextInput::tr(const char *s, const char *c,
    int n)': the translation of 's' in the context 'QWaylandTextInput', by
    the translators installed in the application, or 's' itself where none
    has one. Written by hand on 2026-12-07: Qt's library keeps the
    meta-object of the class to itself, which 'tr' asks, so the ritual asks
    the one moc writes for it, copied into the ritual file; the name of the
    class, the context, is the same in both.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinput.html#tr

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
    #  QString QWaylandTextInput::tr(const char *s, const char *c, int n), by
    #      hand
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), int(n),
    )

  def updateInputMethod(self, queries: Qt.InputMethodQueries) -> None:
    """
    Calls Qt's 'void QWaylandTextInput::updateInputMethod(
    Qt::InputMethodQueries queries)', the function emitting the signal,
    which Qt's code emits when the client in focus tells of a change of
    its text, its cursor, its hints or its language, with the queries
    whose answers changed. Written by hand on 2026-12-07: Qt's library
    keeps the function to itself, so the ritual runs the one moc writes for
    it, copied into the ritual file. It emits the signal of a text input
    Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.updateInputMethod.emit(Qt.InputMethodQuery.ImHints)'; its
    'connect' takes a function, which is handed the queries.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinput.html#updateInputMethod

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
    #  void QWaylandTextInput::updateInputMethod(Qt::InputMethodQueries
    #      queries), by hand
    self.uglySide.call(
        'ritual_cute_text_input_update_input_method', queries.value)
