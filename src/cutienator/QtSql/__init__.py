"""
The 'cutienator.QtSql' package provides the cute classes of the part of
Qt named QtSql, under the name PySide6 has for it.

  from cutienator.QtSql import QSqlDatabaseDefaultConnectionName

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
    'QSqlDatabaseDefaultConnectionName',
    'QSqlDriverCreatorBase',
    'QSqlError',
    'QSqlRelation',
    'QSqlDriverPlugin',
    'QSqlField',
    'QSqlRecord',
    'QSqlDriver',
    'QSqlIndex',
    'QSqlDatabase',
    'QSqlResult',
    'QSqlQuery',
    'QSqlQueryModel',
    'QSqlTableModel',
    'QSqlRelationalDelegate',
    'QSqlRelationalTableModel',
    'QSql',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_sql_database_default_connection_name import (
      QSqlDatabaseDefaultConnectionName)
  from ._q_sql_driver_creator_base import QSqlDriverCreatorBase
  from ._q_sql_error import QSqlError
  from ._q_sql_relation import QSqlRelation
  from ._q_sql_driver_plugin import QSqlDriverPlugin
  from ._q_sql_field import QSqlField
  from ._q_sql_record import QSqlRecord
  from ._q_sql_driver import QSqlDriver
  from ._q_sql_index import QSqlIndex
  from ._q_sql_database import QSqlDatabase
  from ._q_sql_result import QSqlResult
  from ._q_sql_query import QSqlQuery
  from ._q_sql_query_model import QSqlQueryModel
  from ._q_sql_table_model import QSqlTableModel
  from ._q_sql_relational_delegate import QSqlRelationalDelegate
  from ._q_sql_relational_table_model import QSqlRelationalTableModel
  from . import QSql
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QSqlDatabaseDefaultConnectionName':
          '_q_sql_database_default_connection_name',
      'QSqlDriverCreatorBase': '_q_sql_driver_creator_base',
      'QSqlError': '_q_sql_error',
      'QSqlRelation': '_q_sql_relation',
      'QSqlDriverPlugin': '_q_sql_driver_plugin',
      'QSqlField': '_q_sql_field',
      'QSqlRecord': '_q_sql_record',
      'QSqlDriver': '_q_sql_driver',
      'QSqlIndex': '_q_sql_index',
      'QSqlDatabase': '_q_sql_database',
      'QSqlResult': '_q_sql_result',
      'QSqlQuery': '_q_sql_query',
      'QSqlQueryModel': '_q_sql_query_model',
      'QSqlTableModel': '_q_sql_table_model',
      'QSqlRelationalDelegate': '_q_sql_relational_delegate',
      'QSqlRelationalTableModel': '_q_sql_relational_table_model',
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
      'QSql',
  )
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
    'from cutienator.QtSql import QSqlDatabaseDefaultConnectionName'. Python
    calls this for a name the package does not hold yet. A class is brought
    in with its file, which brings in the files that class needs and no
    others. A namespace is a package of its own. A member of an enumerating
    class is taken from that class: C++ has it as a name of the package
    itself. What this gives is kept here for the next time.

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
