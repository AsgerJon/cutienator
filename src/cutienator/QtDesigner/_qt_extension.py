"""
Qt's function 'qt_extension', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-26, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObject
from . import QAbstractExtensionManager, QExtensionManager
from ._q_typeid import Q_TYPEID

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Union


def qt_extension(
    kind: type,
    manager: Union[QExtensionManager, QAbstractExtensionManager],
    object: Optional[QObject],
) -> Optional[Any]:
  """
  Gives the extension Qt Designer has for an object, as the class of
  extensions it is asked for by: the sheet of the properties of a widget,

    sheet = qt_extension(
        QDesignerPropertySheetExtension, core.extensionManager(), widget)
    sheet.setProperty(sheet.indexOf('objectName'), 'ok')

  As Qt's template 'T qt_extension<T>(QAbstractExtensionManager *manager,
  QObject *object)', where 'qt_extension<QDesignerPropertySheetExtension *>(
  manager, widget)' is 'qt_extension(QDesignerPropertySheetExtension,
  manager, widget)'.

  Qt's own words:
  https://doc.qt.io/qt-6/qextensionmanager.html#qt_extension

  Parameters
  ----------

  kind : type
    The class of extensions, one of those 'Q_TYPEID' knows.

  manager : Union[QExtensionManager, QAbstractExtensionManager]
    Who has the extensions, as 'core.extensionManager()'.

  object : Optional[QObject]
    The object, as a widget of a form.

  Returns
  -------

  Optional[Any]
    An object of 'kind', the same as long as the program holds it. It is a
    part of the QObject 'manager.extension' gives, which Qt keeps, and ends
    with that: any use raises 'RuntimeError' from then on. None where there
    is no such extension.

  Raises
  ------

  TypeException
    'kind' is no class, 'manager' is no manager of extensions or 'object' no
    QObject.

  TypeError
    'kind' is no class of extensions.

  RuntimeError
    Qt has removed the manager or the object.
  """
  iid = Q_TYPEID(kind)
  if not isinstance(manager, (QExtensionManager, QAbstractExtensionManager)):
    raise TypeException(
        'manager', manager, QExtensionManager, QAbstractExtensionManager)
  if object is not None and not isinstance(object, QObject):
    raise TypeException('object', object, QObject)
  found = manager.extension(object, iid)
  if found is None or isinstance(found, kind):
    return found
  noted = getattr(found, '__extension_sides__', None)
  if noted is None:
    noted = found.__extension_sides__ = dict()
  side = noted[iid]() if iid in noted else None
  if side is not None:
    return side
  address = Rituals.callFrom(
      'QtCore', 'ritual_ZN7QObject11qt_metacastEPKc',
      int(found.uglySide.getAddress()), iid.encode())
  if not address:
    return None
  side = kind._cuteInside(address, found)
  noted[iid] = held = weakref.ref(side)

  def end(*_: Any) -> None:
    """Ends the use of the part as Qt removes the whole."""
    one = held()
    if one is not None:
      one.uglySide.endLoan('Qt Designer has removed this extension')

  found.destroyed.connect(end)
  return side
