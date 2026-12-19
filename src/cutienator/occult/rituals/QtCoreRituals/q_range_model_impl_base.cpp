//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost, save
//  the 31 rituals ritual_cute_range_model_impl_*, from
//  ritual_cute_range_model_impl_adjust_supported_drag_actions to
//  ritual_cute_range_model_impl_sort, and the include lines of qmimedata.h
//  and qstringlist.h, written by hand on 2026-12-12, and
//  ritual_cute_rollback_bool_commit, written by hand on 2026-12-19, all
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qcompare.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/qmetatype.h>
#include <QtCore/QScopedValueRollback>
#include <QtCore/qmimedata.h>
#include <QtCore/qstringlist.h>

//  QHash<int, QByteArray> QRangeModelImplBase::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK19QRangeModelImplBase9roleNamesEv(
    const QRangeModelImplBase *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  QRangeModelImplBase *QRangeModelImplBase::getImplementation(QRangeModel
//      *model)
extern "C" Q_DECL_EXPORT
QRangeModelImplBase *ritual_ZN19QRangeModelImplBase17getImplementationEP11QRangeModel(
    QRangeModel *model) {
  return QRangeModelImplBase::getImplementation(model);
}

//  const QRangeModelImplBase *QRangeModelImplBase::getImplementation(const
//      QRangeModel *model)
extern "C" Q_DECL_EXPORT
const QRangeModelImplBase *ritual_ZN19QRangeModelImplBase17getImplementationEPK11QRangeModel(
    const QRangeModel *model) {
  return QRangeModelImplBase::getImplementation(model);
}

//  QRangeModelImplBase::QRangeModelImplBase(QRangeModel *itemModel)
extern "C" Q_DECL_EXPORT
QRangeModelImplBase *ritual_ZN19QRangeModelImplBaseC1EP11QRangeModel(
    QRangeModel *itemModel) {
  return new QRangeModelImplBase(itemModel);
}

//  QModelIndex QRangeModelImplBase::createIndex(int row, int column, const
//      void *ptr) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QRangeModelImplBase11createIndexEiiPKv(
    const QRangeModelImplBase *self,
    int row,
    int column,
    const void *ptr) {
  return new QModelIndex(self->createIndex(row, column, ptr));
}

//  QModelIndexList QRangeModelImplBase::persistentIndexList() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK19QRangeModelImplBase19persistentIndexListEv(
    const QRangeModelImplBase *self) {
  return new QList<QModelIndex>(self->persistentIndexList());
}

//  void QRangeModelImplBase::changePersistentIndex(const QModelIndex &from,
//      const QModelIndex &to)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase21changePersistentIndexERK11QModelIndexS2_(
    QRangeModelImplBase *self,
    const QModelIndex *from,
    const QModelIndex *to) {
  self->changePersistentIndex(*from, *to);
}

//  void QRangeModelImplBase::dataChanged(const QModelIndex &from, const
//      QModelIndex &to, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QRangeModelImplBase *self,
    const QModelIndex *from,
    const QModelIndex *to,
    const QList<int> *roles) {
  self->dataChanged(*from, *to, *roles);
}

//  void QRangeModelImplBase::beginResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase15beginResetModelEv(
    QRangeModelImplBase *self) {
  self->beginResetModel();
}

//  void QRangeModelImplBase::endResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase13endResetModelEv(
    QRangeModelImplBase *self) {
  self->endResetModel();
}

//  void QRangeModelImplBase::beginInsertColumns(const QModelIndex &parent,
//      int start, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase18beginInsertColumnsERK11QModelIndexii(
    QRangeModelImplBase *self,
    const QModelIndex *parent,
    int start,
    int count) {
  self->beginInsertColumns(*parent, start, count);
}

//  void QRangeModelImplBase::endInsertColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase16endInsertColumnsEv(
    QRangeModelImplBase *self) {
  self->endInsertColumns();
}

//  void QRangeModelImplBase::beginRemoveColumns(const QModelIndex &parent,
//      int start, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase18beginRemoveColumnsERK11QModelIndexii(
    QRangeModelImplBase *self,
    const QModelIndex *parent,
    int start,
    int count) {
  self->beginRemoveColumns(*parent, start, count);
}

//  void QRangeModelImplBase::endRemoveColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase16endRemoveColumnsEv(
    QRangeModelImplBase *self) {
  self->endRemoveColumns();
}

//  bool QRangeModelImplBase::beginMoveColumns(const QModelIndex
//      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
//      &destParent, int destRow)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase16beginMoveColumnsERK11QModelIndexiiS2_i(
    QRangeModelImplBase *self,
    const QModelIndex *sourceParent,
    int sourceFirst,
    int sourceLast,
    const QModelIndex *destParent,
    int destRow) {
  return self->beginMoveColumns(
      *sourceParent,
      sourceFirst,
      sourceLast,
      *destParent,
      destRow);
}

//  void QRangeModelImplBase::endMoveColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase14endMoveColumnsEv(
    QRangeModelImplBase *self) {
  self->endMoveColumns();
}

//  void QRangeModelImplBase::beginInsertRows(const QModelIndex &parent, int
//      start, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase15beginInsertRowsERK11QModelIndexii(
    QRangeModelImplBase *self,
    const QModelIndex *parent,
    int start,
    int count) {
  self->beginInsertRows(*parent, start, count);
}

//  void QRangeModelImplBase::endInsertRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase13endInsertRowsEv(
    QRangeModelImplBase *self) {
  self->endInsertRows();
}

//  void QRangeModelImplBase::beginRemoveRows(const QModelIndex &parent, int
//      start, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase15beginRemoveRowsERK11QModelIndexii(
    QRangeModelImplBase *self,
    const QModelIndex *parent,
    int start,
    int count) {
  self->beginRemoveRows(*parent, start, count);
}

//  void QRangeModelImplBase::endRemoveRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase13endRemoveRowsEv(
    QRangeModelImplBase *self) {
  self->endRemoveRows();
}

//  bool QRangeModelImplBase::beginMoveRows(const QModelIndex &sourceParent,
//      int sourceFirst, int sourceLast, const QModelIndex &destParent, int
//      destRow)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase13beginMoveRowsERK11QModelIndexiiS2_i(
    QRangeModelImplBase *self,
    const QModelIndex *sourceParent,
    int sourceFirst,
    int sourceLast,
    const QModelIndex *destParent,
    int destRow) {
  return self->beginMoveRows(
      *sourceParent,
      sourceFirst,
      sourceLast,
      *destParent,
      destRow);
}

//  void QRangeModelImplBase::endMoveRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase11endMoveRowsEv(
    QRangeModelImplBase *self) {
  self->endMoveRows();
}

//  void QRangeModelImplBase::beginLayoutChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase17beginLayoutChangeEv(
    QRangeModelImplBase *self) {
  self->beginLayoutChange();
}

//  void QRangeModelImplBase::endLayoutChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRangeModelImplBase15endLayoutChangeEv(
    QRangeModelImplBase *self) {
  self->endLayoutChange();
}

//  AutoConnectPolicy QRangeModelImplBase::autoConnectPolicy() const
extern "C" Q_DECL_EXPORT
QRangeModelImplBase::AutoConnectPolicy ritual_ZNK19QRangeModelImplBase17autoConnectPolicyEv(
    const QRangeModelImplBase *self) {
  return self->autoConnectPolicy();
}

//  Qt::weak_ordering QRangeModelImplBase::compareData(const QVariant &lhs,
//      const QVariant &rhs, const QCollator *collator)
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_ZN19QRangeModelImplBase11compareDataERK8QVariantS2_PK9QCollator(
    const QVariant *lhs,
    const QVariant *rhs,
    const QCollator *collator) {
  return new Qt::weak_ordering(
      QRangeModelImplBase::compareData(
          *lhs,
          *rhs,
          collator));
}

//  QAbstractItemModel &QRangeModelImplBase::itemModel()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN19QRangeModelImplBase9itemModelEv(
    QRangeModelImplBase *self) {
  return &(self->itemModel());
}

//  const QAbstractItemModel &QRangeModelImplBase::itemModel() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK19QRangeModelImplBase9itemModelEv(
    const QRangeModelImplBase *self) {
  return &(self->itemModel());
}

//  QHash<int, QByteArray> QRangeModelImplBase::roleNamesForMetaObject(const
//      QAbstractItemModel &model, const QMetaObject &metaObject)
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZN19QRangeModelImplBase22roleNamesForMetaObjectERK18QAbstractItemModelRK11QMetaObject(
    const QAbstractItemModel *model,
    const QMetaObject *metaObject) {
  return new QHash<int, QByteArray>(
      QRangeModelImplBase::roleNamesForMetaObject(
          *model,
          *metaObject));
}

//  QHash<int, QByteArray> QRangeModelImplBase::roleNamesForSimpleType()
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZN19QRangeModelImplBase22roleNamesForSimpleTypeEv() {
  return new QHash<int, QByteArray>(
      QRangeModelImplBase::roleNamesForSimpleType());
}

//  QScopedValueRollback<bool>
//      QRangeModelImplBase::blockDataChangedDispatch()
extern "C" Q_DECL_EXPORT
QScopedValueRollback<bool> *ritual_ZN19QRangeModelImplBase24blockDataChangedDispatchEv(
    QRangeModelImplBase *self) {
  return new QScopedValueRollback<bool>(self->blockDataChangedDispatch());
}

//  QHash<int, QMetaProperty> QRangeModelImplBase::roleProperties(const
//      QAbstractItemModel &model, const QMetaObject &metaObject)
extern "C" Q_DECL_EXPORT
QHash<int, QMetaProperty> *ritual_ZN19QRangeModelImplBase14rolePropertiesERK18QAbstractItemModelRK11QMetaObject(
    const QAbstractItemModel *model,
    const QMetaObject *metaObject) {
  return new QHash<int, QMetaProperty>(
      QRangeModelImplBase::roleProperties(
          *model,
          *metaObject));
}

//  QHash<int, QMetaProperty> QRangeModelImplBase::columnProperties(const
//      QMetaObject &metaObject)
extern "C" Q_DECL_EXPORT
QHash<int, QMetaProperty> *ritual_ZN19QRangeModelImplBase16columnPropertiesERK11QMetaObject(
    const QMetaObject *metaObject) {
  return new QHash<int, QMetaProperty>(
      QRangeModelImplBase::columnProperties(
          *metaObject));
}

//  bool QRangeModelImplBase::connectProperty(const QModelIndex &index, const
//      QObject *item, QRangeModelDetails::AutoConnectContext *context, int
//      role, const QMetaProperty &property)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase15connectPropertyERK11QModelIndexPK7QObjectPN18QRangeModelDetails18AutoConnectContextEiRK13QMetaProperty(
    const QModelIndex *index,
    const QObject *item,
    QRangeModelDetails::AutoConnectContext *context,
    int role,
    const QMetaProperty *property) {
  return QRangeModelImplBase::connectProperty(
      *index,
      item,
      context,
      role,
      *property);
}

//  bool QRangeModelImplBase::connectPropertyConst(const QModelIndex &index,
//      const QObject *item, QRangeModelDetails::AutoConnectContext *context,
//      int role, const QMetaProperty &property)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase20connectPropertyConstERK11QModelIndexPK7QObjectPN18QRangeModelDetails18AutoConnectContextEiRK13QMetaProperty(
    const QModelIndex *index,
    const QObject *item,
    QRangeModelDetails::AutoConnectContext *context,
    int role,
    const QMetaProperty *property) {
  return QRangeModelImplBase::connectPropertyConst(
      *index,
      item,
      context,
      role,
      *property);
}

//  bool QRangeModelImplBase::connectProperties(const QModelIndex &index,
//      const QObject *item, QRangeModelDetails::AutoConnectContext *context,
//      const QHash<int, QMetaProperty> &properties)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase17connectPropertiesERK11QModelIndexPK7QObjectPN18QRangeModelDetails18AutoConnectContextERK5QHashIi13QMetaPropertyE(
    const QModelIndex *index,
    const QObject *item,
    QRangeModelDetails::AutoConnectContext *context,
    const QHash<int, QMetaProperty> *properties) {
  return QRangeModelImplBase::connectProperties(
      *index,
      item,
      context,
      *properties);
}

//  bool QRangeModelImplBase::connectPropertiesConst(const QModelIndex
//      &index, const QObject *item, QRangeModelDetails::AutoConnectContext
//      *context, const QHash<int, QMetaProperty> &properties)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase22connectPropertiesConstERK11QModelIndexPK7QObjectPN18QRangeModelDetails18AutoConnectContextERK5QHashIi13QMetaPropertyE(
    const QModelIndex *index,
    const QObject *item,
    QRangeModelDetails::AutoConnectContext *context,
    const QHash<int, QMetaProperty> *properties) {
  return QRangeModelImplBase::connectPropertiesConst(
      *index,
      item,
      context,
      *properties);
}

//  int QRangeModelImplBase::sortRole() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRangeModelImplBase8sortRoleEv(
    const QRangeModelImplBase *self) {
  return self->sortRole();
}

//  const QCollator *QRangeModelImplBase::sortCollator() const
extern "C" Q_DECL_EXPORT
const QCollator *ritual_ZNK19QRangeModelImplBase12sortCollatorEv(
    const QRangeModelImplBase *self) {
  return self->sortCollator();
}

//  QVariant QRangeModelImplBase::convertMatchValue(const QVariant &value,
//      Qt::MatchFlags flags)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN19QRangeModelImplBase17convertMatchValueERK8QVariant6QFlagsIN2Qt9MatchFlagEE(
    const QVariant *value,
    int flags) {
  return new QVariant(
      QRangeModelImplBase::convertMatchValue(
          *value,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  bool QRangeModelImplBase::matchValue(const QString &itemData, const
//      QVariant &value, Qt::MatchFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase10matchValueERK7QStringRK8QVariant6QFlagsIN2Qt9MatchFlagEE(
    const QString *itemData,
    const QVariant *value,
    int flags) {
  return QRangeModelImplBase::matchValue(
      *itemData,
      *value,
      QFlags<Qt::MatchFlag>::fromInt(flags));
}

//  bool QRangeModelImplBase::matchValue(const QVariant &itemData, const
//      QVariant &value, Qt::MatchFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase10matchValueERK8QVariantS2_6QFlagsIN2Qt9MatchFlagEE(
    const QVariant *itemData,
    const QVariant *value,
    int flags) {
  return QRangeModelImplBase::matchValue(
      *itemData,
      *value,
      QFlags<Qt::MatchFlag>::fromInt(flags));
}

//  bool QRangeModelImplBase::dropDataOnItem(const QMimeData *data, const
//      QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QRangeModelImplBase14dropDataOnItemEPK9QMimeDataRK11QModelIndex(
    QRangeModelImplBase *self,
    const QMimeData *data,
    const QModelIndex *index) {
  return self->dropDataOnItem(data, *index);
}

//  the QMetaType of QRangeModelImplBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelImplBase() {
  return new QMetaType(QMetaType::fromType<QRangeModelImplBase>());
}

//  a QScopedValueRollback<bool> a ritual of QRangeModelImplBase gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRangeModelImplBase__QScopedValueRollback_bool(
    QScopedValueRollback<bool> *self) {
  delete self;
}

//  void QScopedValueRollback<bool>::commit(), of what
//      'blockDataChangedDispatch' gave; written by hand on 2026-12-19
extern "C" Q_DECL_EXPORT
void ritual_cute_rollback_bool_commit(QScopedValueRollback<bool> *self) {
  self->commit();
}

//  Added by hand on 2026-12-12: the 31 functions Qt declares in
//  QRangeModelImplBase and defines nowhere. QRangeModelImplBase is built
//  on Qt's QtPrivate::QQuasiVirtualInterface of its public header
//  qquasivirtual_impl.h: in the place of functions C++ looks up in the
//  object it holds a table, which Qt's class template QRangeModelImpl
//  fills in for the range of each QRangeModel, and the public template
//  'call<Method>(args...)' calls the function of the table that the alias
//  Qt declares for it names ('QRangeModelImplBase::RowCount' for
//  'rowCount'). Each ritual calls so, as Qt's QRangeModel does in
//  qrangemodel.cpp, with the arguments of Qt's declaration. The
//  QRangeModelImplBase has to be one Qt filled in: on one made alone
//  ('ritual_ZN19QRangeModelImplBaseC1EP11QRangeModel') the table is
//  nothing, and the cute class refuses the call before it comes here
//  (QRangeModelImplBase._requireFilledIn), as it refuses a function Qt
//  added to the table after the version the implementation tells.

//  Qt::DropActions
//      QRangeModelImplBase::adjustSupportedDragActions(Qt::DropActions
//      dragActions), through Qt's
//      call<QRangeModelImplBase::AdjustSupportedDragActions>, written by
//      hand on 2026-12-12
extern "C" Q_DECL_EXPORT
int ritual_cute_range_model_impl_adjust_supported_drag_actions(
    QRangeModelImplBase *self,
    int dragActions) {
  return static_cast<int>((
      self->call<QRangeModelImplBase::AdjustSupportedDragActions>(
          QFlags<Qt::DropAction>::fromInt(dragActions))).toInt());
}

//  Qt::DropActions
//      QRangeModelImplBase::adjustSupportedDropActions(Qt::DropActions
//      dropActions), through Qt's
//      call<QRangeModelImplBase::AdjustSupportedDropActions>, written by
//      hand on 2026-12-12
extern "C" Q_DECL_EXPORT
int ritual_cute_range_model_impl_adjust_supported_drop_actions(
    QRangeModelImplBase *self,
    int dropActions) {
  return static_cast<int>((
      self->call<QRangeModelImplBase::AdjustSupportedDropActions>(
          QFlags<Qt::DropAction>::fromInt(dropActions))).toInt());
}

//  bool QRangeModelImplBase::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const, through Qt's
//      call<QRangeModelImplBase::CanDropMimeData>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_can_drop_mime_data(
    const QRangeModelImplBase *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::CanDropMimeData>(
      data, action, row, column, *parent);
}

//  bool QRangeModelImplBase::clearItemData(const QModelIndex &index),
//      through Qt's call<QRangeModelImplBase::ClearItemData>, written by
//      hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_clear_item_data(
    QRangeModelImplBase *self,
    const QModelIndex *index) {
  return self->call<QRangeModelImplBase::ClearItemData>(*index);
}

//  int QRangeModelImplBase::columnCount(const QModelIndex &parent) const,
//      through Qt's call<QRangeModelImplBase::ColumnCount>, written by hand
//      on 2026-12-12
extern "C" Q_DECL_EXPORT
int ritual_cute_range_model_impl_column_count(
    const QRangeModelImplBase *self,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::ColumnCount>(*parent);
}

//  QVariant QRangeModelImplBase::data(const QModelIndex &index, int role)
//      const, through Qt's call<QRangeModelImplBase::Data>, written by hand
//      on 2026-12-12
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_range_model_impl_data(
    const QRangeModelImplBase *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->call<QRangeModelImplBase::Data>(*index, role));
}

//  bool QRangeModelImplBase::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent), through Qt's call<QRangeModelImplBase::DropMimeData>,
//      written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_drop_mime_data(
    QRangeModelImplBase *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::DropMimeData>(
      data, action, row, column, *parent);
}

//  Qt::ItemFlags QRangeModelImplBase::flags(const QModelIndex &index) const,
//      through Qt's call<QRangeModelImplBase::Flags>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
int ritual_cute_range_model_impl_flags(
    const QRangeModelImplBase *self,
    const QModelIndex *index) {
  return static_cast<int>((
      self->call<QRangeModelImplBase::Flags>(
          *index)).toInt());
}

//  QVariant QRangeModelImplBase::headerData(int section, Qt::Orientation
//      orientation, int role) const, through Qt's
//      call<QRangeModelImplBase::HeaderData>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_range_model_impl_header_data(
    const QRangeModelImplBase *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->call<QRangeModelImplBase::HeaderData>(
          section, orientation, role));
}

//  QModelIndex QRangeModelImplBase::index(int row, int column, const
//      QModelIndex &parent) const, through Qt's
//      call<QRangeModelImplBase::Index>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_cute_range_model_impl_index(
    const QRangeModelImplBase *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->call<QRangeModelImplBase::Index>(
          row, column, *parent));
}

//  bool QRangeModelImplBase::insertColumns(int column, int count, const
//      QModelIndex &parent), through Qt's
//      call<QRangeModelImplBase::InsertColumns>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_insert_columns(
    QRangeModelImplBase *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::InsertColumns>(
      column, count, *parent);
}

//  bool QRangeModelImplBase::insertRows(int row, int count, const
//      QModelIndex &parent), through Qt's
//      call<QRangeModelImplBase::InsertRows>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_insert_rows(
    QRangeModelImplBase *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::InsertRows>(row, count, *parent);
}

//  void QRangeModelImplBase::interfaceVersion(int &version) const, through
//      Qt's call<QRangeModelImplBase::InterfaceVersion>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
void ritual_cute_range_model_impl_interface_version(
    const QRangeModelImplBase *self,
    int *version) {
  self->call<QRangeModelImplBase::InterfaceVersion>(*version);
}

//  void QRangeModelImplBase::invalidateCaches(), through Qt's
//      call<QRangeModelImplBase::InvalidateCaches>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
void ritual_cute_range_model_impl_invalidate_caches(
    QRangeModelImplBase *self) {
  self->call<QRangeModelImplBase::InvalidateCaches>();
}

//  QMap<int, QVariant> QRangeModelImplBase::itemData(const QModelIndex
//      &index) const, through Qt's call<QRangeModelImplBase::ItemData>,
//      written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_cute_range_model_impl_item_data(
    const QRangeModelImplBase *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(
      self->call<QRangeModelImplBase::ItemData>(
          *index));
}

//  QModelIndexList QRangeModelImplBase::match(const QModelIndex &start, int
//      role, const QVariant &value, int hits, Qt::MatchFlags flags) const,
//      through Qt's call<QRangeModelImplBase::Match>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_cute_range_model_impl_match(
    const QRangeModelImplBase *self,
    const QModelIndex *start,
    int role,
    const QVariant *value,
    int hits,
    int flags) {
  return new QList<QModelIndex>(
      self->call<QRangeModelImplBase::Match>(
          *start, role, *value, hits, QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  QMimeData *QRangeModelImplBase::mimeData(const QModelIndexList &indexes)
//      const, through Qt's call<QRangeModelImplBase::MimeData>, written by
//      hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QMimeData *ritual_cute_range_model_impl_mime_data(
    const QRangeModelImplBase *self,
    const QList<QModelIndex> *indexes) {
  return self->call<QRangeModelImplBase::MimeData>(*indexes);
}

//  QStringList QRangeModelImplBase::mimeTypes() const, through Qt's
//      call<QRangeModelImplBase::MimeTypes>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_range_model_impl_mime_types(
    const QRangeModelImplBase *self) {
  return new QStringList(self->call<QRangeModelImplBase::MimeTypes>());
}

//  bool QRangeModelImplBase::moveColumns(const QModelIndex &sourceParent,
//      int sourceColumn, int count, const QModelIndex &destParent, int
//      destColumn), through Qt's call<QRangeModelImplBase::MoveColumns>,
//      written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_move_columns(
    QRangeModelImplBase *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    int count,
    const QModelIndex *destParent,
    int destColumn) {
  return self->call<QRangeModelImplBase::MoveColumns>(
      *sourceParent, sourceColumn, count, *destParent, destColumn);
}

//  bool QRangeModelImplBase::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destParent, int destRow),
//      through Qt's call<QRangeModelImplBase::MoveRows>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_move_rows(
    QRangeModelImplBase *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destParent,
    int destRow) {
  return self->call<QRangeModelImplBase::MoveRows>(
      *sourceParent, sourceRow, count, *destParent, destRow);
}

//  void QRangeModelImplBase::multiData(const QModelIndex &index,
//      QModelRoleDataSpan roleDataSpan) const, through Qt's
//      call<QRangeModelImplBase::MultiData>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
void ritual_cute_range_model_impl_multi_data(
    const QRangeModelImplBase *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->call<QRangeModelImplBase::MultiData>(*index, *roleDataSpan);
}

//  QModelIndex QRangeModelImplBase::parent(const QModelIndex &child) const,
//      through Qt's call<QRangeModelImplBase::Parent>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_cute_range_model_impl_parent(
    const QRangeModelImplBase *self,
    const QModelIndex *child) {
  return new QModelIndex(self->call<QRangeModelImplBase::Parent>(*child));
}

//  bool QRangeModelImplBase::removeColumns(int column, int count, const
//      QModelIndex &parent), through Qt's
//      call<QRangeModelImplBase::RemoveColumns>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_remove_columns(
    QRangeModelImplBase *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::RemoveColumns>(
      column, count, *parent);
}

//  bool QRangeModelImplBase::removeRows(int row, int count, const
//      QModelIndex &parent), through Qt's
//      call<QRangeModelImplBase::RemoveRows>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_remove_rows(
    QRangeModelImplBase *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::RemoveRows>(row, count, *parent);
}

//  int QRangeModelImplBase::rowCount(const QModelIndex &parent) const,
//      through Qt's call<QRangeModelImplBase::RowCount>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
int ritual_cute_range_model_impl_row_count(
    const QRangeModelImplBase *self,
    const QModelIndex *parent) {
  return self->call<QRangeModelImplBase::RowCount>(*parent);
}

//  void QRangeModelImplBase::setAutoConnectPolicy(), through Qt's
//      call<QRangeModelImplBase::SetAutoConnectPolicy>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
void ritual_cute_range_model_impl_set_auto_connect_policy(
    QRangeModelImplBase *self) {
  self->call<QRangeModelImplBase::SetAutoConnectPolicy>();
}

//  bool QRangeModelImplBase::setData(const QModelIndex &index, const
//      QVariant &data, int role), through Qt's
//      call<QRangeModelImplBase::SetData>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_set_data(
    QRangeModelImplBase *self,
    const QModelIndex *index,
    const QVariant *data,
    int role) {
  return self->call<QRangeModelImplBase::SetData>(*index, *data, role);
}

//  bool QRangeModelImplBase::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &data, int role), through Qt's
//      call<QRangeModelImplBase::SetHeaderData>, written by hand on
//      2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_set_header_data(
    QRangeModelImplBase *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *data,
    int role) {
  return self->call<QRangeModelImplBase::SetHeaderData>(
      section, orientation, *data, role);
}

//  bool QRangeModelImplBase::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &data), through Qt's
//      call<QRangeModelImplBase::SetItemData>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_model_impl_set_item_data(
    QRangeModelImplBase *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *data) {
  return self->call<QRangeModelImplBase::SetItemData>(*index, *data);
}

//  QModelIndex QRangeModelImplBase::sibling(int row, int column, const
//      QModelIndex &index) const, through Qt's
//      call<QRangeModelImplBase::Sibling>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_cute_range_model_impl_sibling(
    const QRangeModelImplBase *self,
    int row,
    int column,
    const QModelIndex *index) {
  return new QModelIndex(
      self->call<QRangeModelImplBase::Sibling>(
          row, column, *index));
}

//  void QRangeModelImplBase::sort(int column, Qt::SortOrder order), through
//      Qt's call<QRangeModelImplBase::Sort>, written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
void ritual_cute_range_model_impl_sort(
    QRangeModelImplBase *self,
    int column,
    Qt::SortOrder order) {
  self->call<QRangeModelImplBase::Sort>(column, order);
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
