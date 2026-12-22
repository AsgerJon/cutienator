"""EventClasses tells the cute class of an event Qt hands over, by its
type, and refuses an event of a program that is not of the class its type
says."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple


class EventClasses:
  """
  Qt hands an event to a function as the class the function names, as
  'QEvent *' to 'QObject::event' and 'QObject::eventFilter', while the
  event is of a class built on that one: a key pressed comes as a
  'QKeyEvent', first as a 'ShortcutOverride', then as a 'KeyPress'. A
  QObject says which class it is through its 'metaObject()'; an event
  has none, but its 'type()' says it, as Qt's documentation of
  'QEvent::Type' gives the class of each type. 'findRealClass' gives
  the cute class of that class, so an event Qt hands to 'event' is a
  'QKeyEvent' here, and the keys pressed can be read off it.

  'CLASSES' holds, by the part of Qt, the class of each type Qt always
  makes of that class, as the source of Qt 6.12 makes it: a type is
  there when every event of it Qt makes is of the class, as
  'WindowStateChange', which Qt makes as a 'QWindowStateChangeEvent'
  alone. An event of any other type, as 'LayoutRequest' or a type of the
  program's own, stays of the class the function names. A part whose
  cute classes are not there is passed over.

  The other way round, Qt reads an event a program hands it as the class
  its type says, without a look: 'QEvent(QEvent.Type.KeyPress)' sent to a
  QLineEdit was read as a QKeyEvent, past its end, which ended the program.
  So 'refuse' looks at an event of the program first, and raises
  'ValueError' where Qt would read more than there is (2026-12-22, the
  ledger's P191).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  CLASSES = {
      'QtCore': {
          'QTimerEvent': ('Timer',),
          'QChildEvent': ('ChildAdded', 'ChildPolished', 'ChildRemoved'),
          'QDynamicPropertyChangeEvent': ('DynamicPropertyChange',),
      },
      'QtGui': {
          'QKeyEvent': ('KeyPress', 'KeyRelease', 'ShortcutOverride'),
          'QMouseEvent': (
              'MouseButtonPress', 'MouseButtonRelease',
              'MouseButtonDblClick', 'MouseMove',
              'NonClientAreaMouseButtonPress',
              'NonClientAreaMouseButtonRelease',
              'NonClientAreaMouseButtonDblClick', 'NonClientAreaMouseMove'),
          'QWheelEvent': ('Wheel',),
          'QFocusEvent': ('FocusIn', 'FocusOut', 'FocusAboutToChange'),
          'QEnterEvent': ('Enter',),
          'QPaintEvent': ('Paint',),
          'QMoveEvent': ('Move',),
          'QResizeEvent': ('Resize',),
          'QExposeEvent': ('Expose',),
          'QCloseEvent': ('Close',),
          'QShowEvent': ('Show',),
          'QHideEvent': ('Hide',),
          'QContextMenuEvent': ('ContextMenu',),
          'QInputMethodEvent': ('InputMethod',),
          'QInputMethodQueryEvent': ('InputMethodQuery',),
          'QTabletEvent': ('TabletMove', 'TabletPress', 'TabletRelease',
                           'TabletEnterProximity', 'TabletLeaveProximity'),
          'QDragEnterEvent': ('DragEnter',),
          'QDragMoveEvent': ('DragMove',),
          'QDragLeaveEvent': ('DragLeave',),
          'QDropEvent': ('Drop',),
          'QHoverEvent': ('HoverEnter', 'HoverLeave', 'HoverMove'),
          'QHelpEvent': ('ToolTip', 'WhatsThis', 'QueryWhatsThis'),
          'QStatusTipEvent': ('StatusTip',),
          'QWhatsThisClickedEvent': ('WhatsThisClicked',),
          'QActionEvent': ('ActionAdded', 'ActionChanged', 'ActionRemoved'),
          'QFileOpenEvent': ('FileOpen',),
          'QShortcutEvent': ('Shortcut',),
          'QTouchEvent': ('TouchBegin', 'TouchUpdate', 'TouchEnd',
                          'TouchCancel'),
          'QWindowStateChangeEvent': ('WindowStateChange',),
          'QNativeGestureEvent': ('NativeGesture',),
          'QScrollEvent': ('Scroll',),
          'QScrollPrepareEvent': ('ScrollPrepare',),
          'QScreenOrientationChangeEvent': ('OrientationChange',),
          'QPlatformSurfaceEvent': ('PlatformSurface',),
          'QApplicationStateChangeEvent': ('ApplicationStateChange',),
          'QChildWindowEvent': ('ChildWindowAdded', 'ChildWindowRemoved'),
          'QIconDragEvent': ('IconDrag',),
          'QToolBarChangeEvent': ('ToolBarChange',),
      },
      'QtWidgets': {
          'QGestureEvent': ('Gesture', 'GestureOverride'),
          'QGraphicsSceneMouseEvent': (
              'GraphicsSceneMousePress', 'GraphicsSceneMouseRelease',
              'GraphicsSceneMouseDoubleClick', 'GraphicsSceneMouseMove'),
          'QGraphicsSceneHoverEvent': (
              'GraphicsSceneHoverEnter', 'GraphicsSceneHoverMove',
              'GraphicsSceneHoverLeave'),
          'QGraphicsSceneWheelEvent': ('GraphicsSceneWheel',),
          'QGraphicsSceneContextMenuEvent': ('GraphicsSceneContextMenu',),
          'QGraphicsSceneHelpEvent': ('GraphicsSceneHelp',),
          'QGraphicsSceneDragDropEvent': (
              'GraphicsSceneDragEnter', 'GraphicsSceneDragMove',
              'GraphicsSceneDragLeave', 'GraphicsSceneDrop'),
          'QGraphicsSceneMoveEvent': ('GraphicsSceneMove',),
          'QGraphicsSceneResizeEvent': ('GraphicsSceneResize',),
          'QGraphicsSceneEvent': ('GraphicsSceneLeave',),
      },
      'QtStateMachine': {
          'QStateMachine::SignalEvent': ('StateMachineSignal',),
          'QStateMachine::WrappedEvent': ('StateMachineWrapped',),
      },
  }

  #  The classes that hold nothing the class they are built on does not:
  #  whatever Qt reads of a 'Close', it finds in a plain QEvent of that type
  #  as well, so a program may send one.
  HOLDS_NOTHING = {
      'QCloseEvent': 'QEvent',
      'QShowEvent': 'QEvent',
      'QHideEvent': 'QEvent',
      'QIconDragEvent': 'QEvent',
      'QDragLeaveEvent': 'QEvent',
      'QDragEnterEvent': 'QDragMoveEvent',
      'QMouseEvent': 'QSinglePointEvent',
      'QEnterEvent': 'QSinglePointEvent',
  }

  #  The types Qt reads as a class it keeps to itself, with what a program
  #  calls to have Qt make one.
  OWN_TYPES = {
      'MetaCall': "'QMetaObject.invokeMethod'",
      'UpdateLater': "'update' of the widget",
      'FutureCallOut': 'a QFutureWatcher',
      'ZeroTimerEvent': "'startTimer' of the object",
  }

  #  Likewise, but Qt reads more than the type of it only where it was
  #  posted: a 'DeferredDelete' that is sent deletes the object at once.
  OWN_POSTED_TYPES = {
      'DeferredDelete': "'deleteLater' of the object",
  }

  #  What an event says of itself, beside its type, that has Qt read it as
  #  a class; see 'QEvent.SinglePointEventTag'. One that says a later one of
  #  these says each before it too.
  SAYS = (
      ('ritual_ZNK6QEvent12isInputEventEv', 'QInputEvent'),
      ('ritual_ZNK6QEvent14isPointerEventEv', 'QPointerEvent'),
      ('ritual_ZNK6QEvent18isSinglePointEventEv', 'QSinglePointEvent'),
  )

  #  Fallback Variables

  #  Private Variables
  #  The part and the class of each type, by its number; see '_getTable'.
  __type_classes__ = None
  #  The number of each type of 'OWN_TYPES' and of 'OWN_POSTED_TYPES', with
  #  its name; see '_getOwnTypes'.
  __own_types__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getTable(cls) -> Dict[int, Tuple[str, str]]:
    """
    Gives the part of Qt and the class of each type of 'CLASSES', by
    the number of the type, made the first time it is asked for.

    Raises
    ------

    AttributeError
      'CLASSES' names a type 'QEvent.Type' has not.
    """
    if cls.__type_classes__ is None:
      core = importlib.import_module('..QtCore', __package__)
      table = {}
      for part, classes in cls.CLASSES.items():
        for name, types in classes.items():
          for typeName in types:
            table[getattr(core.QEvent.Type, typeName).value] = (part, name)
      cls.__type_classes__ = table
    return cls.__type_classes__

  @classmethod
  def _getOwnTypes(cls) -> Dict[int, str]:
    """Gives the name of each type of 'OWN_TYPES' and 'OWN_POSTED_TYPES' by
    its number, made the first time it is asked for."""
    if cls.__own_types__ is None:
      core = importlib.import_module('..QtCore', __package__)
      cls.__own_types__ = {
          getattr(core.QEvent.Type, name).value: name
          for name in (*cls.OWN_TYPES, *cls.OWN_POSTED_TYPES)}
    return cls.__own_types__

  @staticmethod
  def _getQtNames(eventClass: type) -> Tuple[str, ...]:
    """Gives the classes of Qt a cute class of an event stands for or is
    built on, the nearest first; looked up once for each class."""
    names = eventClass.__dict__.get('__event_names__', None)
    if names is None:
      names = (*(one.__dict__['__qt_class__'] for one in eventClass.__mro__
                 if one.__dict__.get('__qt_class__', None) is not None),)
      type.__setattr__(eventClass, '__event_names__', names)
    return names

  @classmethod
  def findRealClass(cls, asked: type, address: int) -> type:
    """
    Gives the cute class of the event at an address, by its type, when
    'CLASSES' gives one, its part has cute classes and it is built on
    the class asked for; else the class asked for.

    Parameters
    ----------

    asked : type
      The cute class the function names, as 'QEvent'.

    address : int
      Where the event is.
    """
    number = Rituals.callFrom('QtCore', 'ritual_ZNK6QEvent4typeEv', address)
    found = cls._getTable().get(number, None)
    if found is None:
      return asked
    part, name = found
    if part not in Rituals.getComponents():
      return asked
    real = importlib.import_module('..%s' % part, __package__)
    for word in name.split('::'):
      real = getattr(real, word)
    if isinstance(real, type) and issubclass(real, asked):
      return real
    return asked

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def refuse(
      cls,
      event: Any,
      number: Optional[int] = None,
      posted: bool = False,
  ) -> None:
    """
    Refuses an event a program made that is not of the class Qt reads an
    event of its type as, so that Qt would read past its end. An event Qt
    made is as Qt makes it, and passes.

    Parameters
    ----------

    event : Any
      The cute event.

    number : Optional[int]
      The type the event is about to be given, or None for the one it has.
      One about to be given is looked at in an event Qt made as well.

    posted : bool
      Whether the event is posted, and not handed over for a call.

    Raises
    ------

    ValueError
      Qt reads an event of that type as another class, or as one it keeps
      to itself.
    """
    ugly = event.uglySide
    address = ugly.getAddress()
    if number is None:
      if not ugly.isOurs() and not ugly.isOwned():
        return
      number = Rituals.callFrom(
          'QtCore', 'ritual_ZNK6QEvent4typeEv', address)
    names = cls._getQtNames(type(event))
    own = cls._getOwnTypes().get(number, None)
    instead = cls.OWN_TYPES.get(own, None)
    if posted and instead is None:
      instead = cls.OWN_POSTED_TYPES.get(own, None)
    if instead is not None:
      infoSpec = """Qt reads an event of the type '%s' as a class it keeps to
      itself, and this one is a %s: Qt would read past its end. To have Qt
      make one, call %s."""
      info = infoSpec % (own, names[0], instead)
      raise ValueError(' '.join(info.split()))
    _, wanted = cls._getTable().get(number, (None, 'QEvent'))
    enough = wanted
    while enough in cls.HOLDS_NOTHING and enough not in names:
      enough = cls.HOLDS_NOTHING[enough]
    if enough not in names:
      infoSpec = """Qt reads an event of the type '%s' as a %s, and this one
      is a %s: Qt would read past its end. Make a %s."""
      core = importlib.import_module('..QtCore', __package__)
      wanted = wanted.replace('::', '.')
      info = infoSpec % (
          core.QEvent.Type(number).name, wanted, names[0], wanted)
      raise ValueError(' '.join(info.split()))
    for ritual, wanted in cls.SAYS:
      if wanted in names:
        continue
      if not Rituals.callFrom('QtCore', ritual, address):
        return
      infoSpec = """This event was made with a tag by which Qt reads it as a
      %s, and it is a %s: Qt would read past its end. Make a %s."""
      info = infoSpec % (wanted, names[0], wanted)
      raise ValueError(' '.join(info.split()))
