"""
The namespace 'QtMocConstants' of Qt, a package of 'cutienator.QtCore':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtCore import QtMocConstants
  QtMocConstants.EnumFlags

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
    'EnumFlags',
    'MetaDataFlags',
    'MetaObjectFlag',
    'MethodFlags',
    'PropertyFlags',
    'EnumIsFlag',
    'EnumIsScoped',
    'EnumIs64Bit',
    'IsUnresolvedType',
    'TypeNameIndexMask',
    'IsUnresolvedSignal',
    'DynamicMetaObject',
    'RequiresVariantMetaObject',
    'PropertyAccessInStaticMetaCall',
    'AllocatedMetaObject',
    'AccessPrivate',
    'AccessProtected',
    'AccessPublic',
    'AccessMask',
    'MethodMethod',
    'MethodSignal',
    'MethodSlot',
    'MethodConstructor',
    'MethodTypeMask',
    'MethodCompatibility',
    'MethodCloned',
    'MethodScriptable',
    'MethodRevisioned',
    'MethodIsConst',
    'Invalid',
    'Readable',
    'Writable',
    'Resettable',
    'EnumOrFlag',
    'Alias',
    'Virtual',
    'Override',
    'StdCppSet',
    'Constant',
    'Final',
    'Designable',
    'Scriptable',
    'Stored',
    'User',
    'Required',
    'Bindable',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._enum_flags import EnumFlags
  from ._meta_data_flags import MetaDataFlags
  from ._meta_object_flag import MetaObjectFlag
  from ._method_flags import MethodFlags
  from ._property_flags import PropertyFlags

  EnumIsFlag = EnumFlags.EnumIsFlag
  EnumIsScoped = EnumFlags.EnumIsScoped
  EnumIs64Bit = EnumFlags.EnumIs64Bit
  IsUnresolvedType = MetaDataFlags.IsUnresolvedType
  TypeNameIndexMask = MetaDataFlags.TypeNameIndexMask
  IsUnresolvedSignal = MetaDataFlags.IsUnresolvedSignal
  DynamicMetaObject = MetaObjectFlag.DynamicMetaObject
  RequiresVariantMetaObject = MetaObjectFlag.RequiresVariantMetaObject
  PropertyAccessInStaticMetaCall = (
      MetaObjectFlag.PropertyAccessInStaticMetaCall)
  AllocatedMetaObject = MetaObjectFlag.AllocatedMetaObject
  AccessPrivate = MethodFlags.AccessPrivate
  AccessProtected = MethodFlags.AccessProtected
  AccessPublic = MethodFlags.AccessPublic
  AccessMask = MethodFlags.AccessMask
  MethodMethod = MethodFlags.MethodMethod
  MethodSignal = MethodFlags.MethodSignal
  MethodSlot = MethodFlags.MethodSlot
  MethodConstructor = MethodFlags.MethodConstructor
  MethodTypeMask = MethodFlags.MethodTypeMask
  MethodCompatibility = MethodFlags.MethodCompatibility
  MethodCloned = MethodFlags.MethodCloned
  MethodScriptable = MethodFlags.MethodScriptable
  MethodRevisioned = MethodFlags.MethodRevisioned
  MethodIsConst = MethodFlags.MethodIsConst
  Invalid = PropertyFlags.Invalid
  Readable = PropertyFlags.Readable
  Writable = PropertyFlags.Writable
  Resettable = PropertyFlags.Resettable
  EnumOrFlag = PropertyFlags.EnumOrFlag
  Alias = PropertyFlags.Alias
  Virtual = PropertyFlags.Virtual
  Override = PropertyFlags.Override
  StdCppSet = PropertyFlags.StdCppSet
  Constant = PropertyFlags.Constant
  Final = PropertyFlags.Final
  Designable = PropertyFlags.Designable
  Scriptable = PropertyFlags.Scriptable
  Stored = PropertyFlags.Stored
  User = PropertyFlags.User
  Required = PropertyFlags.Required
  Bindable = PropertyFlags.Bindable
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtMocConstants'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {}
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'EnumFlags': '_enum_flags',
      'MetaDataFlags': '_meta_data_flags',
      'MetaObjectFlag': '_meta_object_flag',
      'MethodFlags': '_method_flags',
      'PropertyFlags': '_property_flags',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'EnumIsFlag': 'EnumFlags',
      'EnumIsScoped': 'EnumFlags',
      'EnumIs64Bit': 'EnumFlags',
      'IsUnresolvedType': 'MetaDataFlags',
      'TypeNameIndexMask': 'MetaDataFlags',
      'IsUnresolvedSignal': 'MetaDataFlags',
      'DynamicMetaObject': 'MetaObjectFlag',
      'RequiresVariantMetaObject': 'MetaObjectFlag',
      'PropertyAccessInStaticMetaCall': 'MetaObjectFlag',
      'AllocatedMetaObject': 'MetaObjectFlag',
      'AccessPrivate': 'MethodFlags',
      'AccessProtected': 'MethodFlags',
      'AccessPublic': 'MethodFlags',
      'AccessMask': 'MethodFlags',
      'MethodMethod': 'MethodFlags',
      'MethodSignal': 'MethodFlags',
      'MethodSlot': 'MethodFlags',
      'MethodConstructor': 'MethodFlags',
      'MethodTypeMask': 'MethodFlags',
      'MethodCompatibility': 'MethodFlags',
      'MethodCloned': 'MethodFlags',
      'MethodScriptable': 'MethodFlags',
      'MethodRevisioned': 'MethodFlags',
      'MethodIsConst': 'MethodFlags',
      'Invalid': 'PropertyFlags',
      'Readable': 'PropertyFlags',
      'Writable': 'PropertyFlags',
      'Resettable': 'PropertyFlags',
      'EnumOrFlag': 'PropertyFlags',
      'Alias': 'PropertyFlags',
      'Virtual': 'PropertyFlags',
      'Override': 'PropertyFlags',
      'StdCppSet': 'PropertyFlags',
      'Constant': 'PropertyFlags',
      'Final': 'PropertyFlags',
      'Designable': 'PropertyFlags',
      'Scriptable': 'PropertyFlags',
      'Stored': 'PropertyFlags',
      'User': 'PropertyFlags',
      'Required': 'PropertyFlags',
      'Bindable': 'PropertyFlags',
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
    'from cutienator.QtCore.QtMocConstants import EnumFlags'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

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
