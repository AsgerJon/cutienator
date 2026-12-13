"""
The 'cutienator.QtXml' package provides the cute classes of the part of
Qt named QtXml, under the name PySide6 has for it.

  from cutienator.QtXml import QDomNode, QDomDocumentType

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QDomNode',
    'QDomDocumentType',
    'QDomDocument',
    'QDomImplementation',
    'QDomAttr',
    'QDomCharacterData',
    'QDomDocumentFragment',
    'QDomEntity',
    'QDomEntityReference',
    'QDomNamedNodeMap',
    'QDomNodeList',
    'QDomNotation',
    'QDomProcessingInstruction',
    'QDomComment',
    'QDomElement',
    'QDomText',
    'QDomCDATASection',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_dom_node import QDomNode
  from ._q_dom_document_type import QDomDocumentType
  from ._q_dom_document import QDomDocument
  from ._q_dom_implementation import QDomImplementation
  from ._q_dom_attr import QDomAttr
  from ._q_dom_character_data import QDomCharacterData
  from ._q_dom_document_fragment import QDomDocumentFragment
  from ._q_dom_entity import QDomEntity
  from ._q_dom_entity_reference import QDomEntityReference
  from ._q_dom_named_node_map import QDomNamedNodeMap
  from ._q_dom_node_list import QDomNodeList
  from ._q_dom_notation import QDomNotation
  from ._q_dom_processing_instruction import QDomProcessingInstruction
  from ._q_dom_comment import QDomComment
  from ._q_dom_element import QDomElement
  from ._q_dom_text import QDomText
  from ._q_dom_c_d_a_t_a_section import QDomCDATASection
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QDomNode': '_q_dom_node',
      'QDomDocumentType': '_q_dom_document_type',
      'QDomDocument': '_q_dom_document',
      'QDomImplementation': '_q_dom_implementation',
      'QDomAttr': '_q_dom_attr',
      'QDomCharacterData': '_q_dom_character_data',
      'QDomDocumentFragment': '_q_dom_document_fragment',
      'QDomEntity': '_q_dom_entity',
      'QDomEntityReference': '_q_dom_entity_reference',
      'QDomNamedNodeMap': '_q_dom_named_node_map',
      'QDomNodeList': '_q_dom_node_list',
      'QDomNotation': '_q_dom_notation',
      'QDomProcessingInstruction': '_q_dom_processing_instruction',
      'QDomComment': '_q_dom_comment',
      'QDomElement': '_q_dom_element',
      'QDomText': '_q_dom_text',
      'QDomCDATASection': '_q_dom_c_d_a_t_a_section',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_dom_document',
       'QDomDocument.ParseResult'):
          'QDomDocument.ParseResult',
      ('_q_dom_node_list',
       'QDomNodeList.const_iterator'):
          'QDomNodeList.const_iterator',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtXml import QDomNode'. Python calls this for a name the
    package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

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
