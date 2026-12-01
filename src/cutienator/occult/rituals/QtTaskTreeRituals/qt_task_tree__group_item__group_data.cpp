//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::GroupItem::GroupData::GroupData()
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupData *ritual_ZN10QtTaskTree9GroupItem9GroupDataC1Ev() {
  return new QtTaskTree::GroupItem::GroupData();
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
