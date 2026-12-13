"""
The 'cutienator.QtScxml' package provides the cute classes of the part
of Qt named QtScxml, under the name PySide6 has for it.

  from cutienator.QtScxml import QScxmlTableData, QScxmlError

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
    'QScxmlTableData',
    'QScxmlError',
    'QScxmlEvent',
    'QScxmlCompiler',
    'QScxmlStateMachine',
    'QScxmlDataModel',
    'QScxmlInvokableServiceFactory',
    'QScxmlInvokableService',
    'QScxmlCppDataModel',
    'QScxmlDynamicScxmlServiceFactory',
    'QScxmlNullDataModel',
    'QScxmlStaticScxmlServiceFactory',
    'QScxmlExecutableContent',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_scxml_table_data import QScxmlTableData
  from ._q_scxml_error import QScxmlError
  from ._q_scxml_event import QScxmlEvent
  from ._q_scxml_compiler import QScxmlCompiler
  from ._q_scxml_state_machine import QScxmlStateMachine
  from ._q_scxml_data_model import QScxmlDataModel
  from ._q_scxml_invokable_service_factory import (
      QScxmlInvokableServiceFactory)
  from ._q_scxml_invokable_service import QScxmlInvokableService
  from ._q_scxml_cpp_data_model import QScxmlCppDataModel
  from ._q_scxml_dynamic_scxml_service_factory import (
      QScxmlDynamicScxmlServiceFactory)
  from ._q_scxml_null_data_model import QScxmlNullDataModel
  from ._q_scxml_static_scxml_service_factory import (
      QScxmlStaticScxmlServiceFactory)
  from . import QScxmlExecutableContent
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QScxmlTableData': '_q_scxml_table_data',
      'QScxmlError': '_q_scxml_error',
      'QScxmlEvent': '_q_scxml_event',
      'QScxmlCompiler': '_q_scxml_compiler',
      'QScxmlStateMachine': '_q_scxml_state_machine',
      'QScxmlDataModel': '_q_scxml_data_model',
      'QScxmlInvokableServiceFactory': '_q_scxml_invokable_service_factory',
      'QScxmlInvokableService': '_q_scxml_invokable_service',
      'QScxmlCppDataModel': '_q_scxml_cpp_data_model',
      'QScxmlDynamicScxmlServiceFactory':
          '_q_scxml_dynamic_scxml_service_factory',
      'QScxmlNullDataModel': '_q_scxml_null_data_model',
      'QScxmlStaticScxmlServiceFactory':
          '_q_scxml_static_scxml_service_factory',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QScxmlExecutableContent',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_scxml_compiler',
       'QScxmlCompiler.Loader'):
          'QScxmlCompiler.Loader',
      ('_q_scxml_data_model',
       'QScxmlDataModel.ForeachLoopBody'):
          'QScxmlDataModel.ForeachLoopBody',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtScxml import QScxmlTableData'. Python calls this for a
    name the package does not hold yet. A class is brought in with its file,
    which brings in the files that class needs and no others. A namespace is
    a package of its own. A member of an enumerating class is taken from that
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
