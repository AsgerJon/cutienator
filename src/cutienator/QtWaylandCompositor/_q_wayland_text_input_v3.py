"""
QWaylandTextInputV3 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandtextinputv3.h, Qt 6.12.0. Changes made here
#  are lost, save '__init__', 'add', 'focus', 'focusSurfaceDestroyed',
#  'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
#  'sendInputMethodEvent', 'sendKeyEvent', 'setFocus', written by hand on
#  2026-12-06, and 'surfaceDisabled', 'surfaceEnabled', 'tr',
#  'updateInputMethod', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QWaylandTextInputV3(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandTextInputV3: a plain Python object standing
  in front of one C++ QWaylandTextInputV3.

  What exists
  -----------

  Every function of Qt's QWaylandTextInputV3 that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'd_func', 'add',
  'focus', 'focusSurfaceDestroyed', 'inputMethodQuery', 'interface',
  'interfaceName', 'isSurfaceEnabled', 'sendInputMethodEvent',
  'sendKeyEvent', 'setFocus', 'surfaceDisabled', 'surfaceEnabled', 'tr',
  'updateInputMethod'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandTextInputV3::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWaylandTextInputV3::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QWaylandTextInputV3Private *QWaylandTextInputV3::d_func()
    const': takes in Python what 'QWaylandTextInputV3Private
    *QWaylandTextInputV3::d_func()' takes.
  - Qt's 'QWaylandTextInputV3::~QWaylandTextInputV3()': the destructor:
    Python never removes a C++ QWaylandTextInputV3.

  What has no ritual
  ------------------

  2 of the 23 functions Qt declares: 2 not a gap. 11 more, which Qt's
  library has no name for, have rituals written by hand on Qt's own code
  copied into the ritual file, and so have 4 more, the 3 functions emitting
  the signals and 'tr', which moc writes on the meta-object Qt's library
  keeps to itself; see 'What to expect'.

  What to expect
  --------------

  - The C++ QWaylandTextInputV3 Python makes is made at once by
    'QWaylandTextInputV3(container, compositor)', as in C++: its
    constructor posts the event by which it adds itself to its container.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandTextInputV3.
  - '__init__', 'add', 'focus', 'focusSurfaceDestroyed',
    'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
    'sendInputMethodEvent', 'sendKeyEvent' and 'setFocus' are written by
    hand, called as C++ calls them, as 'textInput.setFocus(surface)'. Qt's
    library keeps the whole class to itself, so their rituals stand on
    Qt's own code, copied into the ritual file with what the moc of Qt
    writes for the class. A wrong argument is refused with
    'TypeException', a number too large for its type of C++ with
    'OverflowError'. None is refused for the event of
    'sendInputMethodEvent' and 'sendKeyEvent', and for the client of
    'add', which Qt reads at once; so is a bool for an address. 'add'
    refuses with 'ValueError' a number the client already has an object
    of, as Qt's own check does.
  - A QWaylandTextInputV3 Python makes has the meta-object of that copy, a
    second one: Qt's own code looking for the text input of a seat, by
    'qobject_cast' as 'QWaylandTextInputV3::findIn' does, finds none made
    by Python. One Qt made, as 'QWaylandTextInputManagerV3' makes one for
    each seat, has Qt's own.
  - 'surfaceDisabled', 'surfaceEnabled', 'tr' and 'updateInputMethod' are
    written by hand on 2026-12-07, on the functions moc writes for them,
    copied into the ritual file. The first three emit their signals,
    through 'emit' of the signal, as
    'textInput.surfaceEnabled.emit(surface)', of a text input Qt made as
    of one Python made: the signals have the same numbers in both
    meta-objects. 'updateInputMethod' takes a member of
    Qt.InputMethodQuery or a join of them, no int. 'tr' translates in the
    context 'QWaylandTextInputV3', the same in both; text with a zero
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
  __qt_class__ = 'QWaylandTextInputV3'
  #  The signals Qt declares in QWaylandTextInputV3, by name; 'MetaCute'
  #  makes each a 'Signal'.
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
    Calls Qt's 'const QMetaObject *QWaylandTextInputV3::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandTextInputV3::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QWaylandTextInputV310metaObjectEv',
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
    Calls Qt's 'QWaylandTextInputV3::QWaylandTextInputV3(QWaylandObject
    *container, QWaylandCompositor *compositor)', at once, as C++ does: the
    constructor posts the event by which the text input adds itself to
    'container' once the event loop runs. Written by hand on 2026-12-06:
    Qt's library keeps the whole class to itself, so the ritual makes it of
    Qt's own code, copied into the ritual file with what the moc of Qt
    writes for it.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputv3.html

    The meta-object of a text input made here is that copy, a second one
    beside the one Qt's library keeps. Its signals and functions are Qt's,
    but Qt's own code looking for a text input of a seat, as
    'QWaylandTextInputV3::findIn' does for 'QWaylandSeat' and for
    'QWaylandTextInputManagerV3', finds none made here: 'qobject_cast'
    between the two meta-objects does not match.

    Parameters
    ----------

    container : Optional[QWaylandObject]
      Passed on as the address of its C++ object. None is passed on as no
      object: the text input then takes its parent as its container, if
      that is a QWaylandObject, as in C++.

    compositor : Optional[QWaylandCompositor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    TypeException
      'container' is no QWaylandObject and not None, or 'compositor' no
      QWaylandCompositor and not None.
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
    #  QWaylandTextInputV3::QWaylandTextInputV3(QWaylandObject *container,
    #      QWaylandCompositor *compositor), by hand
    self._noteCreation(QWaylandTextInputV3, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_v3_new',
        CuteMixin._addressOf(container), CuteMixin._addressOf(compositor),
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
    Calls Qt's 'QWaylandTextInputV3Private *QWaylandTextInputV3::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputv3.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWaylandTextInputV3Private *', as a
      number; None when Qt gave back no address.
    """
    #  QWaylandTextInputV3Private *QWaylandTextInputV3::d_func()
    return self.uglySide.call('ritual_ZN19QWaylandTextInputV36d_funcEv')

  def add(self, client: int, id: int, version: int) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::add(::wl_client *client, uint32_t
    id, int version)': binds the Wayland client 'client' to the text input,
    as the Wayland object of number 'id'. Written by hand on 2026-12-06, on
    Qt's own code copied into the ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputv3.html#add

    Parameters
    ----------

    client : int
      The address of a 'wl_client', which no cute class stands for, as a
      number, as 'QWaylandClient.client()' gives it. Qt reads the client at
      once, so no client, None or 0, is refused, and so is a bool, which
      C++ does not take for an address.

    id : int
      The number of the new Wayland object, from 0 to 4294967295, a
      'uint32_t'. 0 has the Wayland server library choose the next number
      of its own. A number the client already has an object of is refused,
      as Qt's own check refuses it ("binding to object ... more than
      once"); the Wayland server library would put the new object in the
      place of the old one. Any other number must be the next new one of
      the client, as a request of the client names it: the Wayland server
      library makes no object of one beyond that, and Qt's code then ends
      the program, as in C++.

    version : int
      The version of the protocol the client binds, an 'int'.

    Raises
    ------

    TypeException
      'client', 'id' or 'version' is no int, or 'client' is a bool.

    ValueError
      'client' is 0, no client, or the client already has an object of
      number 'id'.

    OverflowError
      'client' is no address, or 'id' or 'version' too large for the type
      of C++ it is.
    """
    from worktoy.waitaminute import TypeException
    for name, value in (('client', client), ('id', id),
                        ('version', version)):
      if not isinstance(value, int):
        raise TypeException(name, value, int)
    if isinstance(client, bool):
      raise TypeException('client', client, int)
    if not 0 <= client < 2 ** 64:
      raise OverflowError(
          "'client' is the address of a 'wl_client', from 1 to 2**64 - 1, "
          "but %d was given." % client)
    if not client:
      raise ValueError(
          "'QWaylandTextInputV3.add' needs a client: Qt reads the "
          "'wl_client' at once, and 0 is none.")
    if not 0 <= id <= 0xFFFFFFFF:
      raise OverflowError(
          "'id' is a 'uint32_t', from 0 to 4294967295, but %d was given."
          % id)
    if not -2 ** 31 <= version < 2 ** 31:
      raise OverflowError(
          "'version' is an 'int', from -2147483648 to 2147483647, but %d "
          "was given." % version)
    if id:
      #  Qt's check, which its own build leaves out, asked of the Wayland
      #  server library Qt's library runs on.
      import ctypes
      lookup = ctypes.CDLL('libwayland-server.so.0').wl_client_get_object
      lookup.restype = ctypes.c_void_p
      lookup.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
      if lookup(client, id):
        raise ValueError(
            "The client already has an object of number %d: Qt binds an "
            "object to a number once." % id)
    #  void QWaylandTextInputV3::add(::wl_client *client, uint32_t id, int
    #      version), by hand
    self.uglySide.call('ritual_cute_text_input_v3_add', client, id, version)

  def focus(self) -> Optional[QWaylandSurface]:
    """
    Calls Qt's 'QWaylandSurface *QWaylandTextInputV3::focus() const'.
    Written by hand on 2026-12-06, on Qt's own code copied into the ritual
    file.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputv3.html#focus

    Returns
    -------

    Optional[QWaylandSurface]
      The cute object standing for the surface that has the focus. None
      when no surface has it.
    """
    #  QWaylandSurface *QWaylandTextInputV3::focus() const, by hand
    address = self.uglySide.call('ritual_cute_text_input_v3_focus')
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  def focusSurfaceDestroyed(self, a0: Optional[int]) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::focusSurfaceDestroyed(void *a0)',
    which Qt calls itself when the Wayland resource of the surface that has
    the focus goes: the text input forgets the surface and its client. C++
    marks it 'private'; cutienator takes it all the same. Written by hand
    on 2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#focusSurfaceDestroyed

    Parameters
    ----------

    a0 : Optional[int]
      The address of the 'wl_resource' that went, as a number, or None for
      no address. Qt reads nothing of it. A bool is refused: C++ does not
      take it for an address.

    Raises
    ------

    TypeException
      'a0' is no int and not None, or a bool.

    OverflowError
      'a0' is no address, below 0 or from 2**64 on.
    """
    from worktoy.waitaminute import TypeException
    if a0 is not None:
      if not isinstance(a0, int) or isinstance(a0, bool):
        raise TypeException('a0', a0, int, type(None))
      if not 0 <= a0 < 2 ** 64:
        raise OverflowError(
            "'a0' is an address, from 0 to 2**64 - 1, but %d was given."
            % a0)
    #  void QWaylandTextInputV3::focusSurfaceDestroyed(void *a0), by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_focus_surface_destroyed', a0)

  def inputMethodQuery(
      self,
      property: Qt.InputMethodQuery,
      argument: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QWaylandTextInputV3::inputMethodQuery(
    Qt::InputMethodQuery property, QVariant argument) const': what the
    client that has the focus last told of its text, for the input method.
    Written by hand on 2026-12-06, on Qt's own code copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#inputMethodQuery

    Parameters
    ----------

    property : Qt.InputMethodQuery
      Passed on as its number.

    argument : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own. An invalid one, 'QVariant()', is nothing, as in C++.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeException
      'property' is no Qt.InputMethodQuery, or 'argument' no QVariant.
    """
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant, Qt
    if not isinstance(property, Qt.InputMethodQuery):
      raise TypeException('property', property, Qt.InputMethodQuery)
    if not isinstance(argument, QVariant):
      raise TypeException('argument', argument, QVariant)
    #  QVariant QWaylandTextInputV3::inputMethodQuery(Qt::InputMethodQuery
    #      property, QVariant argument) const, by hand
    address = self.uglySide.call(
        'ritual_cute_text_input_v3_input_method_query',
        property.value, CuteMixin._valueOf(argument),
    )
    return QVariant._cuteOwning(address)

  @staticmethod
  def interface() -> Optional[int]:
    """
    Calls Qt's 'const struct wl_interface *QWaylandTextInputV3::interface()'.
    Written by hand on 2026-12-06, on Qt's own code copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#interface

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const struct wl_interface *', as a
      number: the description of the Wayland interface
      'zwp_text_input_v3'. None when Qt gave back no address.
    """
    from ..occult import Rituals
    #  const struct wl_interface *QWaylandTextInputV3::interface(), by hand
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_v3_interface',
    )

  @staticmethod
  def interfaceName() -> QByteArray:
    """
    Calls Qt's 'QByteArray QWaylandTextInputV3::interfaceName()': the name
    of the Wayland interface, 'zwp_text_input_v3'. Written by hand on
    2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#interfaceName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    from ..occult import Rituals
    #  QByteArray QWaylandTextInputV3::interfaceName(), by hand
    address = Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_v3_interface_name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def isSurfaceEnabled(self, surface: Optional[QWaylandSurface]) -> bool:
    """
    Calls Qt's 'bool QWaylandTextInputV3::isSurfaceEnabled(QWaylandSurface
    *surface) const': whether a client enabled text input on the surface.
    Written by hand on 2026-12-06, on Qt's own code copied into the ritual
    file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#isSurfaceEnabled

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object, which Qt compares as it compares a surface.

    Raises
    ------

    TypeException
      'surface' is no QWaylandSurface and not None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  bool QWaylandTextInputV3::isSurfaceEnabled(QWaylandSurface *surface)
    #      const, by hand
    return self.uglySide.call(
        'ritual_cute_text_input_v3_is_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  def sendInputMethodEvent(self, event: QInputMethodEvent) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::sendInputMethodEvent(
    QInputMethodEvent *event)': sends the client that has the focus what
    the input method wrote. Written by hand on 2026-12-06, on Qt's own code
    copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#sendInputMethodEvent

    Parameters
    ----------

    event : QInputMethodEvent
      Passed on as the address of its C++ object, which Qt reads and keeps
      nothing of: it stays Python's own. None is refused: Qt reads the
      event whenever a client has the focus.

    Raises
    ------

    TypeException
      'event' is no QInputMethodEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QInputMethodEvent
    if not isinstance(event, QInputMethodEvent):
      raise TypeException('event', event, QInputMethodEvent)
    #  void QWaylandTextInputV3::sendInputMethodEvent(QInputMethodEvent
    #      *event), by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_send_input_method_event',
        CuteMixin._valueOf(event),
    )

  def sendKeyEvent(self, event: QKeyEvent) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::sendKeyEvent(QKeyEvent *event)':
    sends the client that has the focus the text of the key event. Written
    by hand on 2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#sendKeyEvent

    Parameters
    ----------

    event : QKeyEvent
      Passed on as the address of its C++ object, which Qt reads and keeps
      nothing of: it stays Python's own. None is refused: Qt reads the
      event whenever a client has the focus.

    Raises
    ------

    TypeException
      'event' is no QKeyEvent.
    """
    from worktoy.waitaminute import TypeException
    from ..QtGui import QKeyEvent
    if not isinstance(event, QKeyEvent):
      raise TypeException('event', event, QKeyEvent)
    #  void QWaylandTextInputV3::sendKeyEvent(QKeyEvent *event), by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_send_key_event',
        CuteMixin._valueOf(event),
    )

  def setFocus(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::setFocus(QWaylandSurface
    *surface)': moves the focus of text input to the surface, telling the
    clients of the surface it leaves and of the one it enters. Written by
    hand on 2026-12-06, on Qt's own code copied into the ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#setFocus

    Parameters
    ----------

    surface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object: no surface has the focus then.

    Raises
    ------

    TypeException
      'surface' is no QWaylandSurface and not None.
    """
    from worktoy.waitaminute import TypeException
    from . import QWaylandSurface
    if not isinstance(surface, (QWaylandSurface, type(None))):
      raise TypeException('surface', surface, QWaylandSurface, type(None))
    #  void QWaylandTextInputV3::setFocus(QWaylandSurface *surface), by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_set_focus', CuteMixin._addressOf(surface),
    )

  def surfaceDisabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::surfaceDisabled(QWaylandSurface
    *surface)', the function emitting the signal, which Qt's code emits
    when a client turns the text input off for its surface. Written by
    hand on 2026-12-07: Qt's library keeps the function to itself, so the
    ritual runs the one moc writes for it, copied into the ritual file. It
    emits the signal of a text input Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.surfaceDisabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#surfaceDisabled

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
    #  void QWaylandTextInputV3::surfaceDisabled(QWaylandSurface *surface),
    #      by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_surface_disabled',
        CuteMixin._addressOf(surface),
    )

  def surfaceEnabled(self, surface: Optional[QWaylandSurface]) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::surfaceEnabled(QWaylandSurface
    *surface)', the function emitting the signal, which Qt's code emits
    when a client turns the text input on for its surface. Written by
    hand on 2026-12-07: Qt's library keeps the function to itself, so the
    ritual runs the one moc writes for it, copied into the ritual file. It
    emits the signal of a text input Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.surfaceEnabled.emit(surface)'; its 'connect' takes a
    function, which is handed the surface.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#surfaceEnabled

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
    #  void QWaylandTextInputV3::surfaceEnabled(QWaylandSurface *surface),
    #      by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_surface_enabled',
        CuteMixin._addressOf(surface),
    )

  @staticmethod
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWaylandTextInputV3::tr(const char *s, const char
    *c, int n)': the translation of 's' in the context
    'QWaylandTextInputV3', by the translators installed in the application,
    or 's' itself where none has one. Written by hand on 2026-12-07: Qt's
    library keeps the meta-object of the class to itself, which 'tr' asks,
    so the ritual asks the one moc writes for it, copied into the ritual
    file; the name of the class, the context, is the same in both.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandtextinputv3.html#tr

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
    #  QString QWaylandTextInputV3::tr(const char *s, const char *c, int n),
    #      by hand
    return Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_cute_text_input_v3_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), int(n),
    )

  def updateInputMethod(self, queries: Qt.InputMethodQueries) -> None:
    """
    Calls Qt's 'void QWaylandTextInputV3::updateInputMethod(
    Qt::InputMethodQueries queries)', the function emitting the signal,
    which Qt's code emits when the client in focus tells of a change of
    its text, its cursor, its hints or its language, with the queries
    whose answers changed. Written by hand on 2026-12-07: Qt's library
    keeps the function to itself, so the ritual runs the one moc writes for
    it, copied into the ritual file. It emits the signal of a
    text input Qt made as of one Python made.

    The signal is read through the object, and its 'emit' calls this:
    'textInput.updateInputMethod.emit(Qt.InputMethodQuery.ImHints)';
    its 'connect' takes a function, which is handed the queries.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandtextinputv3.html#updateInputMethod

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
    #  void QWaylandTextInputV3::updateInputMethod(Qt::InputMethodQueries
    #      queries), by hand
    self.uglySide.call(
        'ritual_cute_text_input_v3_update_input_method', queries.value)
