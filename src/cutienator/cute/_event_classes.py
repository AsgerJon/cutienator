"""EventClasses tells the cute class of an event Qt hands over, by its
type."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Tuple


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
      },
  }

  #  Fallback Variables

  #  Private Variables
  #  The part and the class of each type, by its number; see '_getTable'.
  __type_classes__ = None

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
    real = getattr(importlib.import_module('..%s' % part, __package__),
                   name)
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
