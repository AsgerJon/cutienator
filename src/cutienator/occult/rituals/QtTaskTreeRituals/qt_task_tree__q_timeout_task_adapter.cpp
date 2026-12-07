//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::QTimeoutTaskAdapter::QTimeoutTaskAdapter()
extern "C" Q_DECL_EXPORT
QtTaskTree::QTimeoutTaskAdapter *ritual_ZN10QtTaskTree19QTimeoutTaskAdapterC1Ev() {
  return new QtTaskTree::QTimeoutTaskAdapter();
}

//  QtTaskTree::QTimeoutTaskAdapter::~QTimeoutTaskAdapter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QTimeoutTaskAdapterD1Ev(
    QtTaskTree::QTimeoutTaskAdapter *self) {
  delete self;
}

//  void
//      QtTaskTree::QTimeoutTaskAdapter::operator()(std::chrono::milliseconds
//      *task, QTaskInterface *iface)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QTimeoutTaskAdapterclEPNSt6chrono8durationIlSt5ratioILl1ELl1000EEEEPNS_14QTaskInterfaceE(
    QtTaskTree::QTimeoutTaskAdapter *self,
    std::chrono::milliseconds *task,
    QtTaskTree::QTaskInterface *iface) {
  self->operator()(task, iface);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<size_t>
//      QtTaskTree::QTimeoutTaskAdapter::m_timerId
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_10QtTaskTree19QTimeoutTaskAdapter9m_timerId(
    QtTaskTree::QTimeoutTaskAdapter *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<size_t> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_timerId);
}

//  writes the data member std::optional<size_t>
//      QtTaskTree::QTimeoutTaskAdapter::m_timerId
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree19QTimeoutTaskAdapter9m_timerId(
    QtTaskTree::QTimeoutTaskAdapter *self,
    const unsigned long long *value) {
  self->m_timerId = value ? std::optional<size_t>(static_cast<size_t>(*value)) : std::optional<size_t>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QTimeoutTaskAdapter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QTimeoutTaskAdapter() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QTimeoutTaskAdapter>());
}
