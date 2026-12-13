"""
The 'cutienator.QtWaylandCompositor' package provides the cute classes
of the part of Qt named QtWaylandCompositor, under the name PySide6 has
for it.

  from cutienator.QtWaylandCompositor import QWaylandBufferRef

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QWaylandBufferRef',
    'QWaylandOutputMode',
    'QWaylandSurfaceRole',
    'QWaylandObject',
    'QWaylandCompositorExtension',
    'QWaylandDestroyListener',
    'QWaylandKeymap',
    'QWaylandQuickShellIntegration',
    'QWaylandResource',
    'QWaylandShell',
    'QWaylandClient',
    'QWaylandSurface',
    'QWaylandOutput',
    'QWaylandSurfaceGrabber',
    'QWaylandView',
    'QWaylandSeat',
    'QWaylandCompositor',
    'QWaylandDrag',
    'QWaylandIdleInhibitManagerV1',
    'QWaylandInputMethodControl',
    'QWaylandKeyboard',
    'QWaylandPointer',
    'QWaylandQtTextInputMethod',
    'QWaylandQtTextInputMethodManager',
    'QWaylandQtWindowManager',
    'QWaylandQuickCompositor',
    'QWaylandQuickOutput',
    'QWaylandQuickSurface',
    'QWaylandTextInput',
    'QWaylandTextInputManager',
    'QWaylandTextInputManagerV3',
    'QWaylandTextInputV3',
    'QWaylandTouch',
    'QWaylandViewporter',
    'QWaylandXdgOutputManagerV1',
    'QWaylandXdgOutputV1',
    'QWaylandQuickItem',
    'QWaylandQuickXdgOutputV1',
    'QWaylandShellSurface',
    'QWaylandQuickShellSurfaceItem',
    'QWaylandIviApplication',
    'QWaylandIviSurface',
    'QWaylandWlShell',
    'QWaylandWlShellSurface',
    'QWaylandXdgSurface',
    'QWaylandXdgPopup',
    'QWaylandXdgToplevel',
    'QWaylandXdgShell',
    'QWaylandXdgDecorationManagerV1',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_wayland_buffer_ref import QWaylandBufferRef
  from ._q_wayland_output_mode import QWaylandOutputMode
  from ._q_wayland_surface_role import QWaylandSurfaceRole
  from ._q_wayland_object import QWaylandObject
  from ._q_wayland_compositor_extension import QWaylandCompositorExtension
  from ._q_wayland_destroy_listener import QWaylandDestroyListener
  from ._q_wayland_keymap import QWaylandKeymap
  from ._q_wayland_quick_shell_integration import (
      QWaylandQuickShellIntegration)
  from ._q_wayland_resource import QWaylandResource
  from ._q_wayland_shell import QWaylandShell
  from ._q_wayland_client import QWaylandClient
  from ._q_wayland_surface import QWaylandSurface
  from ._q_wayland_output import QWaylandOutput
  from ._q_wayland_surface_grabber import QWaylandSurfaceGrabber
  from ._q_wayland_view import QWaylandView
  from ._q_wayland_seat import QWaylandSeat
  from ._q_wayland_compositor import QWaylandCompositor
  from ._q_wayland_drag import QWaylandDrag
  from ._q_wayland_idle_inhibit_manager_v1 import (
      QWaylandIdleInhibitManagerV1)
  from ._q_wayland_input_method_control import QWaylandInputMethodControl
  from ._q_wayland_keyboard import QWaylandKeyboard
  from ._q_wayland_pointer import QWaylandPointer
  from ._q_wayland_qt_text_input_method import QWaylandQtTextInputMethod
  from ._q_wayland_qt_text_input_method_manager import (
      QWaylandQtTextInputMethodManager)
  from ._q_wayland_qt_window_manager import QWaylandQtWindowManager
  from ._q_wayland_quick_compositor import QWaylandQuickCompositor
  from ._q_wayland_quick_output import QWaylandQuickOutput
  from ._q_wayland_quick_surface import QWaylandQuickSurface
  from ._q_wayland_text_input import QWaylandTextInput
  from ._q_wayland_text_input_manager import QWaylandTextInputManager
  from ._q_wayland_text_input_manager_v3 import QWaylandTextInputManagerV3
  from ._q_wayland_text_input_v3 import QWaylandTextInputV3
  from ._q_wayland_touch import QWaylandTouch
  from ._q_wayland_viewporter import QWaylandViewporter
  from ._q_wayland_xdg_output_manager_v1 import QWaylandXdgOutputManagerV1
  from ._q_wayland_xdg_output_v1 import QWaylandXdgOutputV1
  from ._q_wayland_quick_item import QWaylandQuickItem
  from ._q_wayland_quick_xdg_output_v1 import QWaylandQuickXdgOutputV1
  from ._q_wayland_shell_surface import QWaylandShellSurface
  from ._q_wayland_quick_shell_surface_item import (
      QWaylandQuickShellSurfaceItem)
  from ._q_wayland_ivi_application import QWaylandIviApplication
  from ._q_wayland_ivi_surface import QWaylandIviSurface
  from ._q_wayland_wl_shell import QWaylandWlShell
  from ._q_wayland_wl_shell_surface import QWaylandWlShellSurface
  from ._q_wayland_xdg_surface import QWaylandXdgSurface
  from ._q_wayland_xdg_popup import QWaylandXdgPopup
  from ._q_wayland_xdg_toplevel import QWaylandXdgToplevel
  from ._q_wayland_xdg_shell import QWaylandXdgShell
  from ._q_wayland_xdg_decoration_manager_v1 import (
      QWaylandXdgDecorationManagerV1)
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QWaylandBufferRef': '_q_wayland_buffer_ref',
      'QWaylandOutputMode': '_q_wayland_output_mode',
      'QWaylandSurfaceRole': '_q_wayland_surface_role',
      'QWaylandObject': '_q_wayland_object',
      'QWaylandCompositorExtension': '_q_wayland_compositor_extension',
      'QWaylandDestroyListener': '_q_wayland_destroy_listener',
      'QWaylandKeymap': '_q_wayland_keymap',
      'QWaylandQuickShellIntegration': '_q_wayland_quick_shell_integration',
      'QWaylandResource': '_q_wayland_resource',
      'QWaylandShell': '_q_wayland_shell',
      'QWaylandClient': '_q_wayland_client',
      'QWaylandSurface': '_q_wayland_surface',
      'QWaylandOutput': '_q_wayland_output',
      'QWaylandSurfaceGrabber': '_q_wayland_surface_grabber',
      'QWaylandView': '_q_wayland_view',
      'QWaylandSeat': '_q_wayland_seat',
      'QWaylandCompositor': '_q_wayland_compositor',
      'QWaylandDrag': '_q_wayland_drag',
      'QWaylandIdleInhibitManagerV1': '_q_wayland_idle_inhibit_manager_v1',
      'QWaylandInputMethodControl': '_q_wayland_input_method_control',
      'QWaylandKeyboard': '_q_wayland_keyboard',
      'QWaylandPointer': '_q_wayland_pointer',
      'QWaylandQtTextInputMethod': '_q_wayland_qt_text_input_method',
      'QWaylandQtTextInputMethodManager':
          '_q_wayland_qt_text_input_method_manager',
      'QWaylandQtWindowManager': '_q_wayland_qt_window_manager',
      'QWaylandQuickCompositor': '_q_wayland_quick_compositor',
      'QWaylandQuickOutput': '_q_wayland_quick_output',
      'QWaylandQuickSurface': '_q_wayland_quick_surface',
      'QWaylandTextInput': '_q_wayland_text_input',
      'QWaylandTextInputManager': '_q_wayland_text_input_manager',
      'QWaylandTextInputManagerV3': '_q_wayland_text_input_manager_v3',
      'QWaylandTextInputV3': '_q_wayland_text_input_v3',
      'QWaylandTouch': '_q_wayland_touch',
      'QWaylandViewporter': '_q_wayland_viewporter',
      'QWaylandXdgOutputManagerV1': '_q_wayland_xdg_output_manager_v1',
      'QWaylandXdgOutputV1': '_q_wayland_xdg_output_v1',
      'QWaylandQuickItem': '_q_wayland_quick_item',
      'QWaylandQuickXdgOutputV1': '_q_wayland_quick_xdg_output_v1',
      'QWaylandShellSurface': '_q_wayland_shell_surface',
      'QWaylandQuickShellSurfaceItem': '_q_wayland_quick_shell_surface_item',
      'QWaylandIviApplication': '_q_wayland_ivi_application',
      'QWaylandIviSurface': '_q_wayland_ivi_surface',
      'QWaylandWlShell': '_q_wayland_wl_shell',
      'QWaylandWlShellSurface': '_q_wayland_wl_shell_surface',
      'QWaylandXdgSurface': '_q_wayland_xdg_surface',
      'QWaylandXdgPopup': '_q_wayland_xdg_popup',
      'QWaylandXdgToplevel': '_q_wayland_xdg_toplevel',
      'QWaylandXdgShell': '_q_wayland_xdg_shell',
      'QWaylandXdgDecorationManagerV1':
          '_q_wayland_xdg_decoration_manager_v1',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtWaylandCompositor import QWaylandBufferRef'. Python
    calls this for a name the package does not hold yet. A class is brought
    in with its file, which brings in the files that class needs and no
    others. A namespace is a package of its own. A member of an enumerating
    class is taken from that class: C++ has it as a name of the package
    itself. What this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
