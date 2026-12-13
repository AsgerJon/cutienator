"""
AbstractCute declares an abstract method of Qt in a cute class: abstract
for a class of a program, and a call to Qt on an object Qt made.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from types import FunctionType, MethodType
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any, Optional


class AbstractCute(abstract):
  """
  AbstractCute is worktoy's 'abstract' for an abstract method of Qt, as
  'CuteNum' is worktoy's 'KeeNum' for an enumerating class of Qt. The dev
  tooling writes it over each such method of a class file:

    class QAbstractItemModel(QObject):

      @AbstractCute
      def rowCount(self, parent: QModelIndex) -> int:
        address = parent.uglySide.getAddress()
        return int(self.uglySide.call('ritual_...', address))

  Two things are true of an abstract method of Qt, and worktoy's
  'abstract' says the first alone:

  - A class of a program built on the cute class has to write it: Qt
    calls what the class wrote. worktoy makes no object of a class that
    leaves it unwritten, and none of the cute class itself:
    'QAbstractItemModel()' raises 'MissingImplementation'. Nothing of
    that is changed here.
  - Qt has classes of its own that write it in C++, and hands their
    objects out: 'QListWidget().model()' is an object of Qt's
    'QListModel'. It is an eldritch object, shown as an object of the
    nearest cute class, 'QAbstractListModel', which cutienator makes by
    'cls.__new__(cls)'. A call of the method on it has an answer, the
    one Qt's class gives: 'model.rowCount(QModelIndex())'.

  So the function under 'AbstractCute' has a body, which worktoy's
  'abstract' refuses: the call to Qt. It runs when the method is called
  on an object of a class that did not write the method, which only an
  object Qt made can be.

  What to expect
  --------------

  - To worktoy it is an 'abstract': 'ABCMeta' holds every class to it
    as to any other, alone or under '@overload'.
  - Read on an object, it gives the function under it bound to the
    object, as a function of the class body would be. Read on the
    class, it gives itself.
  - Under '@overload', worktoy's dispatcher calls it with the object
    first, and it calls the function under it.
  - The body the dev tooling writes refuses an object of a Cute++
    class with 'NotImplementedError': a class of a program calling
    'super().rowCount(parent)' reaches it, and Qt has no function of
    its own to run there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isBlank(func: FunctionType) -> bool:
    """Says that the function under it may be declared abstract whatever
    its body holds: worktoy's 'abstract' asks this, and takes a blank
    body alone. Here the body is the call to Qt."""
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DUNDER METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __get__(self, instance: Any, owner: Optional[type] = None) -> Any:
    """Gives the function under it bound to the object it is read on,
    and itself when read on the class."""
    if instance is None:
      return self
    return MethodType(self.__wrapped__, instance)

  def __call__(self, instance: Any, *args, **kwargs) -> Any:
    """Calls the function under it on an object. worktoy's dispatcher
    calls an overload so, with the object first."""
    return self.__wrapped__(instance, *args, **kwargs)
