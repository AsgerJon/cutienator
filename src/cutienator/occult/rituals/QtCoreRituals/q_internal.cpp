//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qnamespace.h>

//  bool QInternal::registerCallback(Callback a0, qInternalCallback a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QInternal16registerCallbackENS_8CallbackEPFbPPvE(
    QInternal::Callback a0,
    void *a1) {
  return QInternal::registerCallback(
      a0,
      reinterpret_cast<qInternalCallback>(a1));
}

//  bool QInternal::unregisterCallback(Callback a0, qInternalCallback a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QInternal18unregisterCallbackENS_8CallbackEPFbPPvE(
    QInternal::Callback a0,
    void *a1) {
  return QInternal::unregisterCallback(
      a0,
      reinterpret_cast<qInternalCallback>(a1));
}

//  bool QInternal::activateCallbacks(Callback a0, void **a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QInternal17activateCallbacksENS_8CallbackEPPv(
    QInternal::Callback a0,
    void **a1) {
  return QInternal::activateCallbacks(a0, a1);
}

//  QInternal::~QInternal()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QInternalD1Ev(QInternal *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QInternal::QInternal()
extern "C" Q_DECL_EXPORT
QInternal *ritual_ZN9QInternalC1Ev() {
  return new QInternal();
}

//  QInternal::QInternal(const QInternal &other)
extern "C" Q_DECL_EXPORT
QInternal *ritual_ZN9QInternalC1ERKS_(const QInternal *other) {
  return new QInternal(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QInternal, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QInternal() {
  return new QMetaType(QMetaType::fromType<QInternal>());
}
