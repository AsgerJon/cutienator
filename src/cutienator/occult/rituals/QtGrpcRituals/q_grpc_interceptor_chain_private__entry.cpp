//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/6.12.0/QtGrpc/private/qgrpcinterceptorchain_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtGrpc/QtGrpc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/private/qgrpcinterceptorchain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <vector>

//  QGrpcInterceptorChainPrivate::Entry::Entry()
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate::Entry *ritual_ZN28QGrpcInterceptorChainPrivate5EntryC1Ev() {
  return new QGrpcInterceptorChainPrivate::Entry();
}

//  QGrpcInterceptorChainPrivate::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGrpcInterceptorChainPrivate5EntryD1Ev(
    QGrpcInterceptorChainPrivate::Entry *self) {
  delete self;
}

//  QGrpcInterceptorChainPrivate::Entry::Entry(void *s, DeleterFn d,
//      std::vector<QtGrpcPrivate::InterceptorCapabilityBinding> b)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate::Entry *ritual_ZN28QGrpcInterceptorChainPrivate5EntryC1EPvPFvS1_ESt6vectorIN13QtGrpcPrivate28InterceptorCapabilityBindingESaIS6_EE(
    void *s,
    void *d,
    const std::vector<QtGrpcPrivate::InterceptorCapabilityBinding> *b) {
  return new QGrpcInterceptorChainPrivate::Entry(
      s,
      reinterpret_cast<QGrpcInterceptorChainPrivate::DeleterFn>(d),
      *b);
}

//  QGrpcInterceptorChainPrivate::Entry::Entry(Entry &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate::Entry *ritual_ZN28QGrpcInterceptorChainPrivate5EntryC1EOS0_(
    QGrpcInterceptorChainPrivate::Entry *other) {
  return new QGrpcInterceptorChainPrivate::Entry(std::move(*other));
}

//  Entry &QGrpcInterceptorChainPrivate::Entry::operator=(Entry &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate::Entry *ritual_ZN28QGrpcInterceptorChainPrivate5EntryaSEOS0_(
    QGrpcInterceptorChainPrivate::Entry *self,
    QGrpcInterceptorChainPrivate::Entry *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGrpcInterceptorChainPrivate::Entry::swap(Entry &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGrpcInterceptorChainPrivate5Entry4swapERS0_(
    QGrpcInterceptorChainPrivate::Entry *self,
    QGrpcInterceptorChainPrivate::Entry *other) {
  self->swap(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void * QGrpcInterceptorChainPrivate::Entry::storage
extern "C" Q_DECL_EXPORT
void *ritual_get_28QGrpcInterceptorChainPrivate5Entry7storage(
    QGrpcInterceptorChainPrivate::Entry *self) {
  return self->storage;
}

//  writes the data member void *
//      QGrpcInterceptorChainPrivate::Entry::storage
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcInterceptorChainPrivate5Entry7storage(
    QGrpcInterceptorChainPrivate::Entry *self,
    void *value) {
  self->storage = value;
}

//  reads the data member DeleterFn
//      QGrpcInterceptorChainPrivate::Entry::deleter
extern "C" Q_DECL_EXPORT
void *ritual_get_28QGrpcInterceptorChainPrivate5Entry7deleter(
    QGrpcInterceptorChainPrivate::Entry *self) {
  return reinterpret_cast<void *>(self->deleter);
}

//  writes the data member DeleterFn
//      QGrpcInterceptorChainPrivate::Entry::deleter
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcInterceptorChainPrivate5Entry7deleter(
    QGrpcInterceptorChainPrivate::Entry *self,
    void *value) {
  self->deleter = reinterpret_cast<QGrpcInterceptorChainPrivate::DeleterFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcInterceptorChainPrivate::Entry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcInterceptorChainPrivate_Entry() {
  return new QMetaType(QMetaType::fromType<QGrpcInterceptorChainPrivate::Entry>());
}
