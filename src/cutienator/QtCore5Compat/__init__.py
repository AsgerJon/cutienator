"""
The 'cutienator.QtCore5Compat' package provides the cute classes of the
part of Qt named QtCore5Compat, under the name PySide6 has for it.

  from cutienator.QtCore5Compat import QJpUnicodeConv, QLinkedListData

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
    'QLinkedListData',
    'QXmlLocator',
    'QRegExp',
    'QTextCodec',
    'QXmlDTDHandler',
    'QXmlDeclHandler',
    'QXmlLexicalHandler',
    'QXmlNamespaceSupport',
    'QXmlParseException',
    'QStringRef',
    'QTextDecoder',
    'QTextEncoder',
    'QXmlAttributes',
    'QXmlErrorHandler',
    'QXmlContentHandler',
    'QXmlInputSource',
    'QXmlEntityResolver',
    'QXmlDefaultHandler',
    'QXmlReader',
    'QXmlSimpleReader',
    'QBinaryJson',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_linked_list_data import QLinkedListData
  from ._q_xml_locator import QXmlLocator
  from ._q_reg_exp import QRegExp
  from ._q_text_codec import QTextCodec
  from ._q_xml_d_t_d_handler import QXmlDTDHandler
  from ._q_xml_decl_handler import QXmlDeclHandler
  from ._q_xml_lexical_handler import QXmlLexicalHandler
  from ._q_xml_namespace_support import QXmlNamespaceSupport
  from ._q_xml_parse_exception import QXmlParseException
  from ._q_string_ref import QStringRef
  from ._q_text_decoder import QTextDecoder
  from ._q_text_encoder import QTextEncoder
  from ._q_xml_attributes import QXmlAttributes
  from ._q_xml_error_handler import QXmlErrorHandler
  from ._q_xml_content_handler import QXmlContentHandler
  from ._q_xml_input_source import QXmlInputSource
  from ._q_xml_entity_resolver import QXmlEntityResolver
  from ._q_xml_default_handler import QXmlDefaultHandler
  from ._q_xml_reader import QXmlReader
  from ._q_xml_simple_reader import QXmlSimpleReader
  from . import QBinaryJson
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QLinkedListData': '_q_linked_list_data',
      'QXmlLocator': '_q_xml_locator',
      'QRegExp': '_q_reg_exp',
      'QTextCodec': '_q_text_codec',
      'QXmlDTDHandler': '_q_xml_d_t_d_handler',
      'QXmlDeclHandler': '_q_xml_decl_handler',
      'QXmlLexicalHandler': '_q_xml_lexical_handler',
      'QXmlNamespaceSupport': '_q_xml_namespace_support',
      'QXmlParseException': '_q_xml_parse_exception',
      'QStringRef': '_q_string_ref',
      'QTextDecoder': '_q_text_decoder',
      'QTextEncoder': '_q_text_encoder',
      'QXmlAttributes': '_q_xml_attributes',
      'QXmlErrorHandler': '_q_xml_error_handler',
      'QXmlContentHandler': '_q_xml_content_handler',
      'QXmlInputSource': '_q_xml_input_source',
      'QXmlEntityResolver': '_q_xml_entity_resolver',
      'QXmlDefaultHandler': '_q_xml_default_handler',
      'QXmlReader': '_q_xml_reader',
      'QXmlSimpleReader': '_q_xml_simple_reader',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QBinaryJson',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtCore5Compat import QXmlSimpleReader'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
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
