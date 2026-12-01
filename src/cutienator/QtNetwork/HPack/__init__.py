"""
The namespace 'HPack' of Qt, a package of 'cutienator.QtNetwork':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtNetwork import HPack
  HPack.CodeEntry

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
    'CodeEntry',
    'PrefixTable',
    'PrefixTableEntry',
    'BitOStream',
    'BitIStream',
    'Decoder',
    'Encoder',
    'FieldLookupTable',
    'HeaderField',
    'HuffmanDecoder',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._h_pack__code_entry import CodeEntry
  from .._h_pack__prefix_table import PrefixTable
  from .._h_pack__prefix_table_entry import PrefixTableEntry
  from .._h_pack__bit_o_stream import BitOStream
  from .._h_pack__bit_i_stream import BitIStream
  from .._h_pack__decoder import Decoder
  from .._h_pack__encoder import Encoder
  from .._h_pack__field_lookup_table import FieldLookupTable
  from .._h_pack__header_field import HeaderField
  from .._h_pack__huffman_decoder import HuffmanDecoder
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'CodeEntry': '_h_pack__code_entry',
      'PrefixTable': '_h_pack__prefix_table',
      'PrefixTableEntry': '_h_pack__prefix_table_entry',
      'BitOStream': '_h_pack__bit_o_stream',
      'BitIStream': '_h_pack__bit_i_stream',
      'Decoder': '_h_pack__decoder',
      'Encoder': '_h_pack__encoder',
      'FieldLookupTable': '_h_pack__field_lookup_table',
      'HeaderField': '_h_pack__header_field',
      'HuffmanDecoder': '_h_pack__huffman_decoder',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'HPack.CodeEntry'. Python calls this for a name the
    package does not hold yet, and what it gives is kept here for the next
    time.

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
    return [*__all__]
