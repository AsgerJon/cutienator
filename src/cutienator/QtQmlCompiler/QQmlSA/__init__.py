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

from .._q_qml_s_a import QQmlSA as _Enums

#  The enums of the namespace, and the names of their
#  members, as names of the package itself, where C++ has
#  them: 'Qt.AlignLeft'.
globals().update({
    name: value for name, value in _Enums.__dict__.items()
    if not name.startswith('_')})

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
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._q_qml_s_a__binding import Binding
  from .._q_qml_s_a__lint_plugin import LintPlugin
  from .._q_qml_s_a__method import Method
  from .._q_qml_s_a__property import Property
  from .._q_qml_s_a__document_edit import DocumentEdit
  from .._q_qml_s_a__element import Element
  from .._q_qml_s_a__logger_warning_id import LoggerWarningId
  from .._q_qml_s_a__pass_manager import PassManager
  from .._q_qml_s_a__source_location import SourceLocation
  from .._q_qml_s_a__fix_suggestion import FixSuggestion
  from .._q_qml_s_a__generic_pass import GenericPass
  from .._q_qml_s_a__element_pass import ElementPass
  from .._q_qml_s_a__property_pass import PropertyPass
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'Binding': '_q_qml_s_a__binding',
      'LintPlugin': '_q_qml_s_a__lint_plugin',
      'Method': '_q_qml_s_a__method',
      'Property': '_q_qml_s_a__property',
      'DocumentEdit': '_q_qml_s_a__document_edit',
      'Element': '_q_qml_s_a__element',
      'LoggerWarningId': '_q_qml_s_a__logger_warning_id',
      'PassManager': '_q_qml_s_a__pass_manager',
      'SourceLocation': '_q_qml_s_a__source_location',
      'FixSuggestion': '_q_qml_s_a__fix_suggestion',
      'GenericPass': '_q_qml_s_a__generic_pass',
      'ElementPass': '_q_qml_s_a__element_pass',
      'PropertyPass': '_q_qml_s_a__property_pass',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QQmlSA.Binding'. Python calls this for a name the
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
    return [*__all__, *(
        name for name in _Enums.__dict__ if not name.startswith('_'))]
