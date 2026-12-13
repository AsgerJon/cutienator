"""
The namespace 'QQmlSA' of Qt, a package of 'cutienator.QtQmlCompiler':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtQmlCompiler import QQmlSA
  QQmlSA.Binding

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
    'Binding',
    'LintPlugin',
    'Method',
    'Property',
    'DocumentEdit',
    'Element',
    'LoggerWarningId',
    'PassManager',
    'SourceLocation',
    'FixSuggestion',
    'GenericPass',
    'ElementPass',
    'PropertyPass',
    'AccessSemantics',
    'BindingType',
    'MethodType',
    'ScopeType',
    'ScriptBindingKind',
    'WarningSeverity',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._binding import Binding
  from ._lint_plugin import LintPlugin
  from ._method import Method
  from ._property import Property
  from ._document_edit import DocumentEdit
  from ._element import Element
  from ._logger_warning_id import LoggerWarningId
  from ._pass_manager import PassManager
  from ._source_location import SourceLocation
  from ._fix_suggestion import FixSuggestion
  from ._generic_pass import GenericPass
  from ._element_pass import ElementPass
  from ._property_pass import PropertyPass
  from ._access_semantics import AccessSemantics
  from ._binding_type import BindingType
  from ._method_type import MethodType
  from ._scope_type import ScopeType
  from ._script_binding_kind import ScriptBindingKind
  from ._warning_severity import WarningSeverity
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QQmlSA'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'Binding': '_binding',
      'LintPlugin': '_lint_plugin',
      'Method': '_method',
      'Property': '_property',
      'DocumentEdit': '_document_edit',
      'Element': '_element',
      'LoggerWarningId': '_logger_warning_id',
      'PassManager': '_pass_manager',
      'SourceLocation': '_source_location',
      'FixSuggestion': '_fix_suggestion',
      'GenericPass': '_generic_pass',
      'ElementPass': '_element_pass',
      'PropertyPass': '_property_pass',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'AccessSemantics': '_access_semantics',
      'BindingType': '_binding_type',
      'MethodType': '_method_type',
      'ScopeType': '_scope_type',
      'ScriptBindingKind': '_script_binding_kind',
      'WarningSeverity': '_warning_severity',
  }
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
      ('_binding', 'Binding'): 'QQmlSA.Binding',
      ('_binding', 'Binding.Bindings'): 'QQmlSA.Binding.Bindings',
      ('_document_edit', 'DocumentEdit'): 'QQmlSA.DocumentEdit',
      ('_element', 'Element'): 'QQmlSA.Element',
      ('_element_pass', 'ElementPass'): 'QQmlSA.ElementPass',
      ('_fix_suggestion', 'FixSuggestion'): 'QQmlSA.FixSuggestion',
      ('_generic_pass', 'GenericPass'): 'QQmlSA.GenericPass',
      ('_lint_plugin', 'LintPlugin'): 'QQmlSA.LintPlugin',
      ('_logger_warning_id', 'LoggerWarningId'): 'QQmlSA.LoggerWarningId',
      ('_method', 'Method'): 'QQmlSA.Method',
      ('_method', 'Method.Methods'): 'QQmlSA.Method.Methods',
      ('_pass_manager', 'PassManager'): 'QQmlSA.PassManager',
      ('_property', 'Property'): 'QQmlSA.Property',
      ('_property_pass', 'PropertyPass'): 'QQmlSA.PropertyPass',
      ('_source_location', 'SourceLocation'): 'QQmlSA.SourceLocation',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtQmlCompiler.QQmlSA import Binding'. Python calls this
    for a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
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
