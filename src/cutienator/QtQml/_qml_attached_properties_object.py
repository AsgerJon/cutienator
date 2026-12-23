"""
Qt's function 'qmlAttachedPropertiesObject', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..cute import CuteSpace
from ..QtCore import QObject
from ._python_types import PythonTypes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


def qmlAttachedPropertiesObject(
    kind: type,
    obj: Optional[QObject],
    create: bool = True,
) -> Optional[QObject]:
  """
  Gives the attached object of an object: what stands behind 'Component' in
  'Component.onCompleted', and behind 'WebChannel' in 'WebChannel.id'. It is
  the one QML itself uses, the same at each call:

    attached = qmlAttachedPropertiesObject(QQmlWebChannel, page)
    attached.setId('page')

  As Qt's template 'QObject *qmlAttachedPropertiesObject<T>(const QObject
  *attachee, bool createIfMissing)', 'qmlAttachedPropertiesObject<
  QQmlWebChannel>(page)' being 'qmlAttachedPropertiesObject(QQmlWebChannel,
  page)'.

  Qt's own words:
  https://doc.qt.io/qt-6/qqml-h.html#qmlAttachedPropertiesObject

  Parameters
  ----------

  kind : type
    The cute class whose attached object is asked for. Two classes of Qt's
    public API have one: QQmlComponent, whose attached object is a
    QQmlComponentAttached, and QQmlWebChannel of QtWebChannelQuick, whose
    attached object is a QQmlWebChannelAttached. So has a class of the
    program with a function 'qmlAttachedProperties'; see 'qmlRegisterType'.

  obj : Optional[QObject]
    The object it is attached to, made by QML or by the program. It stays
    whose it is.

  create : bool
    Whether one is made where there is none yet. May be left out, as in Qt:
    it is then True.

  Returns
  -------

  Optional[QObject]
    None where 'obj' is None, and where there is none and 'create' is
    False, or the function of the program gave None.

  Raises
  ------

  TypeException
    'kind' is no class, 'obj' is no QObject or 'create' is no bool.

  TypeError
    Objects of 'kind' have no attached object. Or the function of the program
    has no return hint naming a class built on QObject, or gave an object of
    another class, or a widget or a window.

  ValueError
    The function of the program gave an object that may go before 'obj': one
    whose parent is another, or whose 'deleteLater' was called.

  RuntimeError
    Qt has removed 'obj'.
  """
  if not isinstance(kind, type):
    raise TypeException('kind', kind, type)
  if obj is not None and not isinstance(obj, QObject):
    raise TypeException('obj', obj, QObject)
  if not isinstance(create, bool):
    raise TypeException('create', create, bool)
  if PythonTypes.findAttaching(kind) is not None:
    return PythonTypes.giveAttached(kind, obj, create)
  place = getattr(kind, '__attached_class__', None)
  if place is None:
    infoSpec = """'%s' has no attached object. Of Qt's classes
    QQmlComponent and QQmlWebChannel have one, and a class of the program
    that has a function 'qmlAttachedProperties'."""
    raise TypeError(' '.join((infoSpec % kind.__name__).split()))
  return CuteSpace.findInPart(*place)._cuteAttachedTo(obj, create)
