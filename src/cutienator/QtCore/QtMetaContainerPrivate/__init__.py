"""
The namespace 'QtMetaContainerPrivate' of Qt, a package of 'cutienator.QtCore':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtCore import QtMetaContainerPrivate
  QtMetaContainerPrivate.QMetaContainerInterface

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from .._qt_meta_container_private import QtMetaContainerPrivate as _Enums

#  The enums of the namespace, and the names of their
#  members, as names of the package itself, where C++ has
#  them: 'Qt.AlignLeft'.
globals().update({
    name: value for name, value in _Enums.__dict__.items()
    if not name.startswith('_')})

__all__ = (
    'QMetaContainerInterface',
    'QMetaAssociationInterface',
    'QMetaSequenceInterface',
    'AssociativeConstIterator',
    'AssociativeIterator',
    'SequentialConstIterator',
    'SequentialIterator',
    'Association',
    'Sequence',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt_meta_container_private__q_meta_container_interface import QMetaContainerInterface
  from .._qt_meta_container_private__q_meta_association_interface import QMetaAssociationInterface
  from .._qt_meta_container_private__q_meta_sequence_interface import QMetaSequenceInterface
  from .._qt_meta_container_private__associative_const_iterator import AssociativeConstIterator
  from .._qt_meta_container_private__associative_iterator import AssociativeIterator
  from .._qt_meta_container_private__sequential_const_iterator import SequentialConstIterator
  from .._qt_meta_container_private__sequential_iterator import SequentialIterator
  from .._qt_meta_container_private__association import Association
  from .._qt_meta_container_private__sequence import Sequence
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QMetaContainerInterface': '_qt_meta_container_private__q_meta_container_interface',
      'QMetaAssociationInterface': '_qt_meta_container_private__q_meta_association_interface',
      'QMetaSequenceInterface': '_qt_meta_container_private__q_meta_sequence_interface',
      'AssociativeConstIterator': '_qt_meta_container_private__associative_const_iterator',
      'AssociativeIterator': '_qt_meta_container_private__associative_iterator',
      'SequentialConstIterator': '_qt_meta_container_private__sequential_const_iterator',
      'SequentialIterator': '_qt_meta_container_private__sequential_iterator',
      'Association': '_qt_meta_container_private__association',
      'Sequence': '_qt_meta_container_private__sequence',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QtMetaContainerPrivate.QMetaContainerInterface'. Python
    calls this for a name the package does not hold yet, and what it gives is
    kept here for the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('..%s' % __class_files__[name], __name__)
      value = getattr(module, name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name))
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the namespace, brought in or not."""
    return [*__all__, *(
        name for name in _Enums.__dict__ if not name.startswith('_'))]
