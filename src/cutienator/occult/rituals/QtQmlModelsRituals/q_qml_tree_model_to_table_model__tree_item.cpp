//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>

//  QQmlTreeModelToTableModel::TreeItem::TreeItem(const QModelIndex &idx, int
//      d, int e)
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::TreeItem *ritual_ZN25QQmlTreeModelToTableModel8TreeItemC1ERK11QModelIndexii(
    const QModelIndex *idx,
    int d,
    int e) {
  return new QQmlTreeModelToTableModel::TreeItem(*idx, d, e);
}

//  bool QQmlTreeModelToTableModel::TreeItem::operator==(const TreeItem
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQmlTreeModelToTableModel8TreeItemeqERKS0_(
    const QQmlTreeModelToTableModel::TreeItem *self,
    const QQmlTreeModelToTableModel::TreeItem *other) {
  return self->operator==(*other);
}

//  reads the data member QPersistentModelIndex
//      QQmlTreeModelToTableModel::TreeItem::index
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_25QQmlTreeModelToTableModel8TreeItem5index(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return &self->index;
}

//  writes the data member QPersistentModelIndex
//      QQmlTreeModelToTableModel::TreeItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem5index(
    QQmlTreeModelToTableModel::TreeItem *self,
    const QPersistentModelIndex *value) {
  self->index = *value;
}

//  reads the data member int QQmlTreeModelToTableModel::TreeItem::depth
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel8TreeItem5depth(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return self->depth;
}

//  writes the data member int QQmlTreeModelToTableModel::TreeItem::depth
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem5depth(
    QQmlTreeModelToTableModel::TreeItem *self,
    int value) {
  self->depth = value;
}

//  reads the data member bool QQmlTreeModelToTableModel::TreeItem::expanded
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQmlTreeModelToTableModel8TreeItem8expanded(
    QQmlTreeModelToTableModel::TreeItem *self) {
  return self->expanded;
}

//  writes the data member bool QQmlTreeModelToTableModel::TreeItem::expanded
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel8TreeItem8expanded(
    QQmlTreeModelToTableModel::TreeItem *self,
    bool value) {
  self->expanded = value;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QList<QQmlTreeModelToTableModel::TreeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTreeModelToTableModel::TreeItem> *ritual_list_make_QQmlTreeModelToTableModel__TreeItem() {
  return new QList<QQmlTreeModelToTableModel::TreeItem>();
}

//  void QList<QQmlTreeModelToTableModel::TreeItem>::append(const
//      QQmlTreeModelToTableModel::TreeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTreeModelToTableModel__TreeItem(
    QList<QQmlTreeModelToTableModel::TreeItem> *self,
    const QQmlTreeModelToTableModel::TreeItem *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlTreeModelToTableModel::TreeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTreeModelToTableModel__TreeItem(
    const QList<QQmlTreeModelToTableModel::TreeItem> *self) {
  return self->size();
}

//  const QQmlTreeModelToTableModel::TreeItem
//      &QList<QQmlTreeModelToTableModel::TreeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::TreeItem *ritual_list_at_QQmlTreeModelToTableModel__TreeItem(
    const QList<QQmlTreeModelToTableModel::TreeItem> *self,
    long long index) {
  return new QQmlTreeModelToTableModel::TreeItem(self->at(index));
}

//  QList<QQmlTreeModelToTableModel::TreeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTreeModelToTableModel__TreeItem(
    QList<QQmlTreeModelToTableModel::TreeItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QQmlTreeModelToTableModel::TreeItem::~TreeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlTreeModelToTableModel8TreeItemD1Ev(
    QQmlTreeModelToTableModel::TreeItem *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_table_model)

//  the QMetaType of QQmlTreeModelToTableModel::TreeItem, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTreeModelToTableModel_TreeItem() {
  return new QMetaType(QMetaType::fromType<QQmlTreeModelToTableModel::TreeItem>());
}

//  the QMetaType of QList<QQmlTreeModelToTableModel::TreeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTreeModelToTableModel__TreeItem() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTreeModelToTableModel::TreeItem>>());
}

//  the QMetaSequence of QList<QQmlTreeModelToTableModel::TreeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTreeModelToTableModel__TreeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTreeModelToTableModel::TreeItem>>());
}

#endif  // QT_CONFIG(qml_table_model)
