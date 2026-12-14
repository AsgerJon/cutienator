//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-14 (the ledger's P2):
//  ritual_ZN10QtTaskTree9GroupItem9GroupDataC1ERKS1_ added, the copy
//  constructor C++ writes itself, which the class file names and
//  RitualGenerator writes now.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::GroupItem::GroupData::GroupData()
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupData *ritual_ZN10QtTaskTree9GroupItem9GroupDataC1Ev() {
  return new QtTaskTree::GroupItem::GroupData();
}

//  QtTaskTree::GroupItem::GroupData::GroupData(const
//      QtTaskTree::GroupItem::GroupData &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupData *ritual_ZN10QtTaskTree9GroupItem9GroupDataC1ERKS1_(
    const QtTaskTree::GroupItem::GroupData *other) {
  return new QtTaskTree::GroupItem::GroupData(*other);
}

//  reads the data member std::optional<int>
//      QtTaskTree::GroupItem::GroupData::m_parallelLimit
extern "C" Q_DECL_EXPORT
long long *ritual_get_10QtTaskTree9GroupItem9GroupData15m_parallelLimit(
    QtTaskTree::GroupItem::GroupData *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_parallelLimit);
}

//  writes the data member std::optional<int>
//      QtTaskTree::GroupItem::GroupData::m_parallelLimit
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem9GroupData15m_parallelLimit(
    QtTaskTree::GroupItem::GroupData *self,
    const long long *value) {
  self->m_parallelLimit = value ? std::optional<int>(static_cast<int>(*value)) : std::optional<int>();
}

//  reads the data member std::optional<WorkflowPolicy>
//      QtTaskTree::GroupItem::GroupData::m_workflowPolicy
extern "C" Q_DECL_EXPORT
long long *ritual_get_10QtTaskTree9GroupItem9GroupData16m_workflowPolicy(
    QtTaskTree::GroupItem::GroupData *self) {
  static thread_local long long held;
  return [](const std::optional<QtTaskTree::WorkflowPolicy> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_workflowPolicy);
}

//  writes the data member std::optional<WorkflowPolicy>
//      QtTaskTree::GroupItem::GroupData::m_workflowPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem9GroupData16m_workflowPolicy(
    QtTaskTree::GroupItem::GroupData *self,
    const long long *value) {
  self->m_workflowPolicy = value ? std::optional<QtTaskTree::WorkflowPolicy>(static_cast<QtTaskTree::WorkflowPolicy>(*value)) : std::optional<QtTaskTree::WorkflowPolicy>();
}

//  reads the data member std::optional<Iterator>
//      QtTaskTree::GroupItem::GroupData::m_iterator
extern "C" Q_DECL_EXPORT
QtTaskTree::Iterator *ritual_get_10QtTaskTree9GroupItem9GroupData10m_iterator(
    QtTaskTree::GroupItem::GroupData *self) {
  return [](std::optional<QtTaskTree::Iterator> given) -> QtTaskTree::Iterator * {
    return given ? new QtTaskTree::Iterator(std::move(*given)) : nullptr;
  }(self->m_iterator);
}

//  writes the data member std::optional<Iterator>
//      QtTaskTree::GroupItem::GroupData::m_iterator
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem9GroupData10m_iterator(
    QtTaskTree::GroupItem::GroupData *self,
    const QtTaskTree::Iterator *value) {
  self->m_iterator = value ? std::optional<QtTaskTree::Iterator>(*value) : std::optional<QtTaskTree::Iterator>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtTaskTree::GroupItem::GroupData::~GroupData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9GroupItem9GroupDataD1Ev(
    QtTaskTree::GroupItem::GroupData *self) {
  delete self;
}

//  reads the data member GroupHandler
//      QtTaskTree::GroupItem::GroupData::m_groupHandler
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupHandler *ritual_get_10QtTaskTree9GroupItem9GroupData14m_groupHandler(
    QtTaskTree::GroupItem::GroupData *self) {
  return &self->m_groupHandler;
}

//  writes the data member GroupHandler
//      QtTaskTree::GroupItem::GroupData::m_groupHandler
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem9GroupData14m_groupHandler(
    QtTaskTree::GroupItem::GroupData *self,
    const QtTaskTree::GroupItem::GroupHandler *value) {
  self->m_groupHandler = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::GroupItem::GroupData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_GroupItem_GroupData() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::GroupItem::GroupData>());
}
