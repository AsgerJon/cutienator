"""
The namespace 'QDrawBorderPixmap' of Qt, a package of
'cutienator.QtWidgets': what Qt writes inside it, under the names C++
has for it.

  from cutienator.QtWidgets import QDrawBorderPixmap
  QDrawBorderPixmap.DrawingHint

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'DrawingHint',
    'DrawingHints',
    'OpaqueTopLeft',
    'OpaqueTop',
    'OpaqueTopRight',
    'OpaqueLeft',
    'OpaqueCenter',
    'OpaqueRight',
    'OpaqueBottomLeft',
    'OpaqueBottom',
    'OpaqueBottomRight',
    'OpaqueCorners',
    'OpaqueEdges',
    'OpaqueFrame',
    'OpaqueAll',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._drawing_hint import DrawingHint
  from ._drawing_hint import DrawingHints

  OpaqueTopLeft = DrawingHint.OpaqueTopLeft
  OpaqueTop = DrawingHint.OpaqueTop
  OpaqueTopRight = DrawingHint.OpaqueTopRight
  OpaqueLeft = DrawingHint.OpaqueLeft
  OpaqueCenter = DrawingHint.OpaqueCenter
  OpaqueRight = DrawingHint.OpaqueRight
  OpaqueBottomLeft = DrawingHint.OpaqueBottomLeft
  OpaqueBottom = DrawingHint.OpaqueBottom
  OpaqueBottomRight = DrawingHint.OpaqueBottomRight
  OpaqueCorners = DrawingHint.OpaqueCorners
  OpaqueEdges = DrawingHint.OpaqueEdges
  OpaqueFrame = DrawingHint.OpaqueFrame
  OpaqueAll = DrawingHint.OpaqueAll
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QDrawBorderPixmap'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {}
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'DrawingHint': '_drawing_hint',
      'DrawingHints': '_drawing_hint',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'OpaqueTopLeft': 'DrawingHint',
      'OpaqueTop': 'DrawingHint',
      'OpaqueTopRight': 'DrawingHint',
      'OpaqueLeft': 'DrawingHint',
      'OpaqueCenter': 'DrawingHint',
      'OpaqueRight': 'DrawingHint',
      'OpaqueBottomLeft': 'DrawingHint',
      'OpaqueBottom': 'DrawingHint',
      'OpaqueBottomRight': 'DrawingHint',
      'OpaqueCorners': 'DrawingHint',
      'OpaqueEdges': 'DrawingHint',
      'OpaqueFrame': 'DrawingHint',
      'OpaqueAll': 'DrawingHint',
  }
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
    'from cutienator.QtWidgets.QDrawBorderPixmap import DrawingHint'. Python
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
