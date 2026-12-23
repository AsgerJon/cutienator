"""
QSqlRelationalDelegate edits a column of a QSqlRelationalTableModel by a list
of what the other table has.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22 (the ledger's P196) from Qt's header
#  'qsqlrelationaldelegate.h', and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..QtCore import Qt
from ..QtWidgets import QComboBox, QStyledItemDelegate
from . import QSqlDriver, QSqlRelationalTableModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QAbstractItemModel, QModelIndex
  from ..QtWidgets import QStyleOptionViewItem, QWidget
  from . import QSqlTableModel


class QSqlRelationalDelegate(QStyledItemDelegate):
  """
  A delegate giving a QComboBox for a column of a QSqlRelationalTableModel
  that stands for a row of another table: the list shows what the relation
  displays, and the choice writes the key of that row.

    model = QSqlRelationalTableModel()
    model.setTable('employee')
    model.setRelation(2, QSqlRelation('city', 'id', 'name'))
    view.setModel(model)
    view.setItemDelegate(QSqlRelationalDelegate(view))

  Qt writes the whole class in its header, on functions a program can call
  too, and no library of Qt holds it. So it has no ritual: this one is built
  on the cute QStyledItemDelegate and does what Qt's does, line by line.

  Qt's own words: https://doc.qt.io/qt-6/qsqlrelationaldelegate.html
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _fieldIndex(model: QSqlTableModel, fieldName: str) -> int:
    """Gives the column of a field of a table, whose name may be escaped as
    the database writes it."""
    from ..QtSql import QSqlTableModel
    driver = QSqlTableModel.database(model).driver()
    kind = QSqlDriver.IdentifierType.FieldName
    if driver.isIdentifierEscaped(fieldName, kind):
      fieldName = driver.stripDelimiters(fieldName, kind)
    return QSqlTableModel.fieldIndex(model, fieldName)

  @staticmethod
  def _findTables(model: Optional[QAbstractItemModel], column: int) -> Tuple[
      Optional[QSqlRelationalTableModel], Optional[QSqlTableModel]]:
    """Gives a model where it is a QSqlRelationalTableModel, and the table a
    column of it stands for a row of; None for each there is not."""
    if not isinstance(model, QSqlRelationalTableModel):
      return None, None
    return model, model._askVirtual('relationModel', column)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def createEditor(
      self,
      parent: Optional[QWidget],
      option: QStyleOptionViewItem,
      index: QModelIndex,
  ) -> Optional[QWidget]:
    """Gives the list of what the other table has, or the editor of any
    other column."""
    model, table = self._findTables(index.model(), index.column())
    if table is None:
      return super().createEditor(parent, option, index)
    combo = QComboBox(parent)
    combo.setModel(table)
    combo.setModelColumn(self._fieldIndex(
        table, QSqlRelationalTableModel.relation(model,
        index.column()).displayColumn()))
    combo.installEventFilter(self)
    return combo

  def setEditorData(
      self,
      editor: Optional[QWidget],
      index: QModelIndex,
  ) -> None:
    """Has the list show what the model displays, where the model gives the
    key of the other table to edit."""
    if not index.isValid():
      return
    if isinstance(editor, QComboBox):
      shown = index.data(Qt.ItemDataRole.DisplayRole)
      if shown.isValid():
        editor.setProperty('currentText', shown)
      else:
        QComboBox.setCurrentText(editor, '')
      return
    super().setEditorData(editor, index)

  def setModelData(
      self,
      editor: Optional[QWidget],
      model: Optional[QAbstractItemModel],
      index: QModelIndex,
  ) -> None:
    """Writes the choice into the model: what it displays, and the key."""
    if not index.isValid():
      return
    relational, table = self._findTables(model, index.column())
    if table is None or not isinstance(editor, QComboBox):
      super().setModelData(editor, model, index)
      return
    relation = QSqlRelationalTableModel.relation(relational, index.column())
    for fieldName, role in (
        (relation.displayColumn(), Qt.ItemDataRole.DisplayRole),
        (relation.indexColumn(), Qt.ItemDataRole.EditRole)):
      chosen = table.index(
          QComboBox.currentIndex(editor), self._fieldIndex(table, fieldName))
      relational.setData(index, table.data(chosen, role), role)
