//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ItemData::ItemData()
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_ZN18qdesigner_internal8ItemDataC1Ev() {
  return new qdesigner_internal::ItemData();
}

//  qdesigner_internal::ItemData::ItemData(const QListWidgetItem *item, bool
//      editor)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_ZN18qdesigner_internal8ItemDataC1EPK15QListWidgetItemb(
    const QListWidgetItem *item,
    bool editor) {
  return new qdesigner_internal::ItemData(item, editor);
}

//  qdesigner_internal::ItemData::ItemData(const QTableWidgetItem *item, bool
//      editor)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_ZN18qdesigner_internal8ItemDataC1EPK16QTableWidgetItemb(
    const QTableWidgetItem *item,
    bool editor) {
  return new qdesigner_internal::ItemData(item, editor);
}

//  qdesigner_internal::ItemData::ItemData(const QTreeWidgetItem *item, int
//      column)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_ZN18qdesigner_internal8ItemDataC1EPK15QTreeWidgetItemi(
    const QTreeWidgetItem *item,
    int column) {
  return new qdesigner_internal::ItemData(item, column);
}

//  QListWidgetItem
//      *qdesigner_internal::ItemData::createListItem(DesignerIconCache
//      *iconCache, bool editor) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK18qdesigner_internal8ItemData14createListItemEPNS_17DesignerIconCacheEb(
    const qdesigner_internal::ItemData *self,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor) {
  return self->createListItem(iconCache, editor);
}

//  QTableWidgetItem
//      *qdesigner_internal::ItemData::createTableItem(DesignerIconCache
//      *iconCache, bool editor) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK18qdesigner_internal8ItemData15createTableItemEPNS_17DesignerIconCacheEb(
    const qdesigner_internal::ItemData *self,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor) {
  return self->createTableItem(iconCache, editor);
}

//  void qdesigner_internal::ItemData::fillTreeItemColumn(QTreeWidgetItem
//      *item, int column, DesignerIconCache *iconCache) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal8ItemData18fillTreeItemColumnEP15QTreeWidgetItemiPNS_17DesignerIconCacheE(
    const qdesigner_internal::ItemData *self,
    QTreeWidgetItem *item,
    int column,
    qdesigner_internal::DesignerIconCache *iconCache) {
  self->fillTreeItemColumn(item, column, iconCache);
}

//  bool qdesigner_internal::ItemData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal8ItemData7isValidEv(
    const qdesigner_internal::ItemData *self) {
  return self->isValid();
}

//  bool operator==(const ItemData &lhs, const ItemData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_8ItemDataES2_(
    const qdesigner_internal::ItemData *lhs,
    const qdesigner_internal::ItemData *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ItemData &lhs, const ItemData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_8ItemDataES2_(
    const qdesigner_internal::ItemData *lhs,
    const qdesigner_internal::ItemData *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::ItemData::~ItemData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal8ItemDataD1Ev(
    qdesigner_internal::ItemData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  qdesigner_internal::ItemData::ItemData(const qdesigner_internal::ItemData
//      &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_ZN18qdesigner_internal8ItemDataC1ERKS0_(
    const qdesigner_internal::ItemData *other) {
  return new qdesigner_internal::ItemData(*other);
}

//  reads the data member QHash<int, QVariant>
//      qdesigner_internal::ItemData::m_properties
extern "C" Q_DECL_EXPORT
QHash<int, QVariant> *ritual_get_18qdesigner_internal8ItemData12m_properties(
    qdesigner_internal::ItemData *self) {
  return &self->m_properties;
}

//  writes the data member QHash<int, QVariant>
//      qdesigner_internal::ItemData::m_properties
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal8ItemData12m_properties(
    qdesigner_internal::ItemData *self,
    const QHash<int, QVariant> *value) {
  self->m_properties = *value;
}

//  QList<qdesigner_internal::ItemData>::QList()
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::ItemData> *ritual_list_make_qdesigner_internal__ItemData() {
  return new QList<qdesigner_internal::ItemData>();
}

//  void QList<qdesigner_internal::ItemData>::append(const
//      qdesigner_internal::ItemData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qdesigner_internal__ItemData(
    QList<qdesigner_internal::ItemData> *self,
    const qdesigner_internal::ItemData *element) {
  self->append(*element);
}

//  qsizetype QList<qdesigner_internal::ItemData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qdesigner_internal__ItemData(
    const QList<qdesigner_internal::ItemData> *self) {
  return self->size();
}

//  const qdesigner_internal::ItemData
//      &QList<qdesigner_internal::ItemData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
qdesigner_internal::ItemData *ritual_list_at_qdesigner_internal__ItemData(
    const QList<qdesigner_internal::ItemData> *self,
    long long index) {
  return new qdesigner_internal::ItemData(self->at(index));
}

//  QList<qdesigner_internal::ItemData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qdesigner_internal__ItemData(
    QList<qdesigner_internal::ItemData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ItemData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ItemData() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ItemData>());
}

//  the QMetaType of QList<qdesigner_internal::ItemData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qdesigner_internal__ItemData() {
  return new QMetaType(QMetaType::fromType<QList<qdesigner_internal::ItemData>>());
}

//  the QMetaSequence of QList<qdesigner_internal::ItemData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qdesigner_internal__ItemData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qdesigner_internal::ItemData>>());
}
