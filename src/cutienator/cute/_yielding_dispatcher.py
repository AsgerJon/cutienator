"""
YieldingDispatcher is a dispatcher of worktoy that lets what a program put
on one object go before it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


def _gatherBody() -> Dict[str, Any]:
  """
  Gives the body of 'YieldingDispatcher': all a Dispatcher has, from itself
  and from what it is built on, but the two functions that make Python ask it
  before the object, '__set__' and '__delete__'.
  """
  body = dict()  # type: Dict[str, Any]
  for one in reversed(Dispatcher.__mro__):
    if one is not object:
      body.update(vars(one))
  for name in ('__set__', '__delete__', '__dict__', '__weakref__',
               '__namespace__'):
    body.pop(name, None)
  body['__module__'] = __name__
  body['__doc__'] = """
  The dispatcher of a name of Qt that a program put something of its own at,
  on one object:

    label.mousePressEvent = self.onPress      # an overloaded name of Qt

  Python reads 'label.mousePressEvent' from the class first where what
  stands there has a '__set__', as a Dispatcher of worktoy has: it refuses
  the assignment above, and nothing on the object would ever be found. So at
  the first such assignment 'PutOnObject' makes the dispatcher at that one
  name one of this class. It is the very object it was, with the forms it
  had, and every call goes through the same function of it as before, at the
  same cost. It only has no '__set__' and no '__delete__' any more, so that
  Python reads it after the object, as it reads any function of a class.
  'super()' and 'QLabel.mousePressEvent(label, event)' never look at the
  object, and still reach Qt's own.

  You never make one. It says it is a Dispatcher wherever one is asked for by
  'isinstance', as worktoy does to put a late class into its signatures.
  """
  body['__class__'] = property(lambda self: Dispatcher)
  return body


#  Not based on Dispatcher, whose '__set__' it would have then. The body
#  refuses nothing: 'PutOnObject' says what may be put on an object.
YieldingDispatcher = type('YieldingDispatcher', (), _gatherBody())
