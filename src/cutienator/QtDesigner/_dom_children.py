"""
How the Dom classes of Qt Designer keep their children. Qt's 'ui4_p.h'
has a class for each kind of element of a '.ui' file, as DomWidget for
'<widget>', and an object of one holds those of its children: it deletes
them as it goes, a setter of an element deletes the child it replaces, and
'clear...' and 'read' delete those they replace too. C++ says nothing of
that to an object that is no QObject. So each cute object of a Dom class
notes the cute objects it handed out of its children, under the name of
their element, and when Qt deletes a child, its cute objects, and those of
the children inside it, are emptied first: using one raises RuntimeError,
naming why, where C++ would read freed memory and end the program.

A child the program holds keeps its parent alive ('__held_inside__'), so
a parent Python owns is never deleted while a child of it is held.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 (his word "script"), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterable, List, Optional


def _childrenOf(node: Any) -> Dict[str, List[Any]]:
  """The cute objects of the children 'node' handed out, by element."""
  found = node.__dict__.get('__dom_children__', None)
  if found is None:
    found = {}
    node.__dom_children__ = found
  return found


def domChild(parent: Any, cls: type, element: str,
             address: Optional[int]) -> Optional[Any]:
  """
  Gives the cute object of the child of 'parent' at 'address', of the
  element 'element': the one handed out before, where it is still there,
  else a new one, which lives inside the parent and holds it alive. None
  for no address: the element is not there.
  """
  if not address:
    return None
  held = _childrenOf(parent).setdefault(element, [])
  held[:] = [one for one in held if one() is not None]
  for one in held:
    child = one()
    if type(child) is cls and child.uglySide.getAddress() == address:
      return child
  child = cls._cuteInside(address, parent)
  held.append(weakref.ref(child))
  return child


def domChildren(parent: Any, cls: type, element: str, countRitual: str,
                atRitual: str) -> List[Any]:
  """Gives the cute objects of the children of 'parent' Qt holds as the
  list of the element 'element', in its order."""
  count = parent.uglySide.call(countRitual)
  out = []
  for place in range(count):
    address = parent.uglySide.call(atRitual, place)
    out.append(domChild(parent, cls, element, address))
  return out


def _emptyTree(node: Any, reason: str) -> None:
  """Empties the cute object 'node', and those of the children inside
  it that it handed out: Qt deleted them with it."""
  name = type(node).__name__
  for element, held in list(_childrenOf(node).items()):
    for one in held:
      child = one()
      if child is not None:
        _emptyTree(child, '%s, and with it this child of it' % reason)
  _childrenOf(node).clear()
  ugly = node.__ugly_side__
  if ugly is not None and not ugly.isEmptied():
    ugly.endLoan('Qt deleted this %s: %s' % (name, reason))
  node.__held_inside__ = None


def domEmpty(parent: Any, elements: Iterable[str], reason: str) -> None:
  """
  Empties the cute objects 'parent' handed out of its children of the
  elements named, and of the children inside those: Qt is about to delete
  them. 'reason' says why, as 'a DomUI was given another element'.
  """
  held = _childrenOf(parent)
  for element in elements:
    for one in held.pop(element, ()):
      child = one()
      if child is not None:
        _emptyTree(child, reason)


def domCheck(parent: Any, child: Any, function: str) -> None:
  """
  Refuses, before Qt, a child that Qt would mishandle: None (Qt notes the
  element as there and 'write' reads through no object); one Python does
  not own (it is in a tree already, which would delete it a second time);
  and 'parent' itself or a tree holding it (Qt would go round it for
  ever).

  Raises
  ------

  TypeError
    'child' is None.

  ValueError
    'child' is in a tree already, or holds 'parent'.
  """
  owner = type(parent).__name__
  if child is None:
    infoSpec = """'%s.%s' takes an object, not None: Qt notes the
    element as there, and 'write' then reads through no object and ends
    the program."""
    raise TypeError(' '.join((infoSpec % (owner, function)).split()))
  if not child.uglySide.isOwned():
    infoSpec = """'%s.%s' takes a %s that is the program's own, as a new
    one, or one 'take...' gave back. This one is part of a tree already,
    which deletes it as it goes: given to a second, it would be deleted
    twice."""
    info = infoSpec % (owner, function, type(child).__name__)
    raise ValueError(' '.join(info.split()))
  node = parent
  while node is not None:
    if node is child:
      infoSpec = """'%s.%s' was handed the %s it is part of: Qt would
      go round the tree for ever as it writes or deletes it."""
      info = infoSpec % (owner, function, type(child).__name__)
      raise ValueError(' '.join(info.split()))
    node = node.__held_inside__


def domCheckList(parent: Any, children: Any, cls: type,
                 function: str) -> List[Any]:
  """
  Gives the children of a list or tuple as a list, each checked as
  'domCheck' does, and of the class 'cls'; the same one twice is refused,
  as Qt would delete it twice.

  Raises
  ------

  TypeError
    An item is None or of another class.

  ValueError
    An item is in a tree already, holds 'parent', or comes twice.
  """
  items = [*children]
  for item in items:
    if item is not None and not isinstance(item, cls):
      infoSpec = """'%s.%s' takes a list of %s, and was handed a %s
      in it."""
      info = infoSpec % (
          type(parent).__name__, function, cls.__name__,
          type(item).__name__)
      raise TypeError(' '.join(info.split()))
    domCheck(parent, item, function)
  seen = set()
  for item in items:
    if id(item) in seen:
      infoSpec = """'%s.%s' was handed the same %s twice: Qt would
      delete it twice."""
      info = infoSpec % (type(parent).__name__, function, cls.__name__)
      raise ValueError(' '.join(info.split()))
    seen.add(id(item))
  return items


def domAdopt(parent: Any, child: Any, element: str) -> None:
  """Notes that 'child', handed to Qt, is now the child of 'parent' of
  the element 'element': it holds its parent alive, and is emptied with
  it."""
  child.__held_inside__ = parent
  held = _childrenOf(parent).setdefault(element, [])
  held.append(weakref.ref(child))
