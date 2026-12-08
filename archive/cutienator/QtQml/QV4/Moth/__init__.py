"""
The namespace 'QV4::Moth' of Qt, a package of 'cutienator.QtQml':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtQml import QV4
  QV4.Moth.ByteCodeHandler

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
    'ByteCodeHandler',
    'Instr',
    'InstrInfo',
    'Instruction',
    'StackSlot',
    'VME',
    'BytecodeGenerator',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ..._q_v4__moth__byte_code_handler import ByteCodeHandler
  from ..._q_v4__moth__instr import Instr
  from ..._q_v4__moth__instr_info import InstrInfo
  from ..._q_v4__moth__instruction import Instruction
  from ..._q_v4__moth__stack_slot import StackSlot
  from ..._q_v4__moth__v_m_e import VME
  from ..._q_v4__moth__bytecode_generator import BytecodeGenerator
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'ByteCodeHandler': '_q_v4__moth__byte_code_handler',
      'Instr': '_q_v4__moth__instr',
      'InstrInfo': '_q_v4__moth__instr_info',
      'Instruction': '_q_v4__moth__instruction',
      'StackSlot': '_q_v4__moth__stack_slot',
      'VME': '_q_v4__moth__v_m_e',
      'BytecodeGenerator': '_q_v4__moth__bytecode_generator',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QV4.Moth.ByteCodeHandler'. Python calls this for a name
    the package does not hold yet, and what it gives is kept here for the
    next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('...%s' % __class_files__[name], __name__)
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
    return [*__all__]
