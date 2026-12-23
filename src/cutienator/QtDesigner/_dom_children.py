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

A Dom object Qt hands a function of a program, as the DomWidget of
'QAbstractFormBuilder.create', is lent for that call alone: Qt deletes
the tree it read as 'load' ends. What is read of it ends with the call,
and so does what the program put in it; see 'domAdopt'. One the program
gives back for Qt to keep is Qt's from then on; see 'domHandBack'.

A DomProperty, a DomBrush and a DomLayoutItem hold one child of those
they may hold, which their kind names. 'take...' takes it out and leaves
the kind naming it, and Qt reads the child the kind names without
looking: such a node is noted as it loses its child, and a tree holding
it is refused before Qt reads it; see 'domCheckWhole'. Out of a tree Qt
lent for a call that child is not taken at all; see 'domCheckTake'.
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


def _emptyTree(node: Any, reason: str, deleted: bool = True) -> None:
  """
  Empties the cute object 'node', and those of the children inside it
  that it handed out: Qt deleted them with it, or, where 'deleted' is
  False, holds them now and deletes them when it says nothing of. Each
  is taken out of what the one it lives inside notes as lent for a call
  with it (its '__members_read__'), so that the end of the call does not
  empty it a second time; see 'CuteMixin._settleSides'.
  """
  name = type(node).__name__
  for element, held in list(_childrenOf(node).items()):
    for one in held:
      child = one()
      if child is not None:
        _emptyTree(
            child, '%s, and with it this child of it' % reason, deleted)
  _childrenOf(node).clear()
  holder = node.__held_inside__
  members = None if holder is None else holder.__members_read__
  if members:
    members[:] = [one for one in members if one() is not node]
  node.__members_read__ = None
  ugly = node.__ugly_side__
  if ugly is not None and not ugly.isEmptied():
    spec = 'Qt deleted this %s: %s'
    if not deleted:
      spec = 'Qt holds this %s now: %s'
    ugly.endLoan(spec % (name, reason))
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
  """
  Notes that 'child', handed to Qt, is now the child of 'parent' of the
  element 'element': it holds its parent alive, and is emptied with it.
  Where Qt lent 'parent' to a function of the program for one call, as
  the DomWidget a 'createDom' of a program is handed, 'child' ends with
  that call too, and the children it handed out with it: Qt deletes them
  with the rest of the form, as 'save' ends; see '_noteLent'.
  """
  child.__held_inside__ = parent
  held = _childrenOf(parent).setdefault(element, [])
  held.append(weakref.ref(child))
  members = parent.__members_read__
  if members is not None:
    _noteLent(child)
    members.append(weakref.ref(child))


def _noteLent(node: Any) -> None:
  """
  Has each child 'node' handed out end with it, as 'CuteMixin._endLoan'
  ends what was read of an object Qt lent for a call: each is noted in
  its '__members_read__', and so are the children of each.
  """
  if node.__members_read__ is None:
    node.__members_read__ = []
  members = node.__members_read__
  for held in _childrenOf(node).values():
    for one in held:
      child = one()
      if child is None:
        continue
      if any(other() is child for other in members):
        continue
      _noteLent(child)
      members.append(weakref.ref(child))


def domHandBack(function: str, given: Any, cls: type,
                needed: bool) -> Optional[int]:
  """
  Gives the address of the Dom object a function of a program gave back
  for Qt to keep, as the DomWidget of a 'createDom' the program wrote,
  and ends the use of its cute object, and of the children it handed
  out: Qt deletes them with the rest of the form, when it says nothing
  of. None gives no address.

  Parameters
  ----------

  function : str
    The name of the function of the program, for the messages.

  given : Any
    What it gave back.

  cls : type
    The Dom class Qt asked for.

  needed : bool
    Whether Qt reads what it is given without looking, so that None is
    refused, as for the DomWidget of the window 'save' writes.

  Raises
  ------

  TypeError
    'given' is of another class, or None where Qt needs an object.
  ValueError
    'given' is not the program's own: Qt lent it for the call, or it is
    in a tree already, which would delete it a second time.
  """
  if given is None:
    if not needed:
      return None
    infoSpec = """'%s' gave None, and Qt reads the %s it asked for
    without looking."""
    info = infoSpec % (function, cls.__name__)
    raise TypeError(' '.join(info.split()))
  if not isinstance(given, cls):
    infoSpec = """'%s' has to give a %s, as Qt's own does, but gave a
    '%s'."""
    info = infoSpec % (function, cls.__name__, type(given).__name__)
    raise TypeError(' '.join(info.split()))
  given.uglySide.getAddress()
  if not given.uglySide.isOwned():
    infoSpec = """'%s' has to give a %s that is the program's own, as a
    new one, or one Qt's own '%s' gave back. This one is part of a tree
    already, or Qt lent it for the call: Qt would delete it twice."""
    info = infoSpec % (function, cls.__name__, function)
    raise ValueError(' '.join(info.split()))
  address = type(given)._addressOf(given, cls.__qt_class__)
  reason = """'%s' gave it to Qt, which deletes it with the rest of the
  form""" % function
  _emptyTree(given, ' '.join(reason.split()), False)
  return address


def domHandBackList(function: str, given: Any, cls: type) -> List[int]:
  """
  Gives the addresses of the Dom objects a function of a program gave
  back as a list for Qt to keep, as the DomProperty of a
  'computeProperties' the program wrote, each as 'domHandBack' gives
  one. Every one is checked before any is given.

  Raises
  ------

  TypeError
    'given' is no list or tuple, or holds None or an object of another
    class.
  ValueError
    One is not the program's own, or the same one comes twice: Qt would
    delete it twice.
  """
  if not isinstance(given, (list, tuple)):
    infoSpec = """'%s' has to give a list of %s, as Qt's own does, but
    gave a '%s'."""
    info = infoSpec % (function, cls.__name__, type(given).__name__)
    raise TypeError(' '.join(info.split()))
  items = [*given]
  seen = set()
  for item in items:
    if item is None or not isinstance(item, cls):
      infoSpec = """'%s' has to give a list of %s, and gave a '%s' in
      it."""
      info = infoSpec % (function, cls.__name__, type(item).__name__)
      raise TypeError(' '.join(info.split()))
    item.uglySide.getAddress()
    if not item.uglySide.isOwned():
      infoSpec = """'%s' has to give %s that are the program's own, as
      new ones, or those Qt's own '%s' gave back. One is part of a tree
      already, or Qt lent it for the call: Qt would delete it twice."""
      info = infoSpec % (function, cls.__name__, function)
      raise ValueError(' '.join(info.split()))
    if id(item) in seen:
      infoSpec = """'%s' gave the same %s twice: Qt would delete it
      twice."""
      info = infoSpec % (function, cls.__name__)
      raise ValueError(' '.join(info.split()))
    seen.add(id(item))
  return [domHandBack(function, item, cls, True) for item in items]


def domLend(cls: type, address: Optional[int]) -> Optional[Any]:
  """
  Gives a new cute object of 'cls' standing for a Dom object Qt lends a
  function of the program for one call, in a list, as the DomProperty
  'applyProperties' is handed: what is read of it is noted, to end with
  it; see 'domEndLent'. None for no address.
  """
  if not address:
    return None
  lent = cls._cuteInside(address, None)
  lent.__members_read__ = []
  return lent


def domEndLent(lent: Iterable[Any], function: str) -> None:
  """Ends the use of each cute object 'domLend' made for a call to
  'function', and of what was read of it, as the call has ended."""
  for one in lent:
    if one is None or one.uglySide.isEmptied():
      continue
    one._endLoan("Qt lent it to '%s' for that call alone" % function)


#  The nodes of a class with a kind, a DomProperty, a DomBrush or a
#  DomLayoutItem, out of which 'take...' took the child the kind names:
#  each may name a child it holds no more; see 'domNoteTaken'. Written by
#  hand on 2026-12-21.
_TAKEN_FROM = []  # type: List[Any]


def _kindName(node: Any) -> Optional[str]:
  """The name of the element the kind of 'node' names, where that is an
  element holding a child, as 'IconSet'; else None, as for 'Bool'."""
  name = node.kind().name
  return name if name in type(node).__dom_elements__ else None


def _isHollow(node: Any) -> bool:
  """Says whether the kind of 'node' names an element holding a child
  that is not there: 'take...' took it out, and Qt's 'clear', which would
  name no element again, is private."""
  name = _kindName(node)
  if name is None:
    return False
  return getattr(node, 'element%s' % name)() is None


def domCheckTake(node: Any, element: str, function: str) -> None:
  """
  Refuses, before Qt, to take the child of a node with a kind out of a
  tree Qt lent for a call, where the kind names that child: Qt goes on
  reading the tree after the call, and reads the child the kind names
  without looking, through nothing. A node of the program's own may lose
  it; see 'domNoteTaken'.

  Raises
  ------

  ValueError
    Qt lent 'node', and its kind names 'element'.
  """
  if node.__members_read__ is None or _kindName(node) != element:
    return
  infoSpec = """'%s.%s' would take the child its kind names out of a %s
  Qt lent for a call: Qt reads the tree on after the call, and that child
  without looking, through nothing."""
  name = type(node).__name__
  info = infoSpec % (name, function, name)
  raise ValueError(' '.join(info.split()))


def domNoteTaken(node: Any, address: Optional[int]) -> None:
  """
  Notes a node with a kind out of which 'take...' took a child, where it
  took one, as its kind then names a child it holds no more; see
  'domCheckWhole'. Those Qt has deleted since are let go of.
  """
  _TAKEN_FROM[:] = [
      one for one in _TAKEN_FROM
      if one.__ugly_side__ is not None and not one.__ugly_side__.isEmptied()]
  if address and not any(one is node for one in _TAKEN_FROM):
    _TAKEN_FROM.append(node)


def domCheckWhole(root: Any, function: str) -> None:
  """
  Refuses, before Qt reads it, a Dom object holding a node whose kind
  names a child it holds no more, as a DomProperty of the kind 'IconSet'
  whose DomResourceIcon 'takeElementIconSet' took out: Qt reads the child
  the kind names without looking, through nothing, and the program ends.
  Every cute function handing Qt a Dom object calls this first; a list or
  a tuple is checked one by one, and None passes. Only the nodes noted by
  'domNoteTaken' are asked, each as it is now: one given a child again,
  or deleted, is let go of.

  Raises
  ------

  ValueError
    'root' is such a node, or holds one.
  """
  if not _TAKEN_FROM or root is None:
    return
  if isinstance(root, (list, tuple)):
    for one in root:
      domCheckWhole(one, function)
    return
  for node in [*_TAKEN_FROM]:
    ugly = node.__ugly_side__
    if ugly is None or ugly.isEmptied() or not _isHollow(node):
      _TAKEN_FROM[:] = [one for one in _TAKEN_FROM if one is not node]
      continue
    held = node
    while held is not None and held is not root:
      held = held.__held_inside__
    if held is None:
      continue
    name, kind = type(node).__name__, _kindName(node)
    where = 'a %s' % name
    if node is not root:
      where = 'a %s holding a %s' % (type(root).__name__, name)
    infoSpec = """'%s' was handed %s of the kind '%s', which holds no
    %s: 'takeElement%s' took it out, and Qt reads the child the kind
    names without looking, through nothing. Give it one with
    'setElement%s' first."""
    info = infoSpec % (function, where, kind, kind, kind, kind)
    raise ValueError(' '.join(info.split()))
