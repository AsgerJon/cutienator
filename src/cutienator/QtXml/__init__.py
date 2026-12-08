"""
The 'cutienator.QtXml' package provides the cute classes of the part of
Qt named QtXml, under the name PySide6 has for it.

  from cutienator.QtXml import QDomImplementationPrivate, QDomNodePrivate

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
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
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
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_dom_document',
       'QDomDocument.ParseResult'):
          'QDomDocument.ParseResult',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtXml import QDomCDATASection'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
