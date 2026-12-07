//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptorchain.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, rituals for functions the generator leaves out: 2. Kept as
//  it is when the generator runs again. Edited by hand on 2026-12-06:
//  ritual_cute_chain_add, for QGrpcInterceptorChain.addHelper.
#include <QtGrpc/qgrpcinterceptorchain.h>
#include <QtCore/QSpan>
#include <QtCore/qvarlengtharray.h>

//  QGrpcInterceptorChain::QGrpcInterceptorChain()
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainC1Ev() {
  return new QGrpcInterceptorChain();
}

//  QGrpcInterceptorChain::~QGrpcInterceptorChain()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChainD1Ev(QGrpcInterceptorChain *self) {
  delete self;
}

//  QGrpcInterceptorChain::QGrpcInterceptorChain(QGrpcInterceptorChain
//      &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainC1EOS_(
    QGrpcInterceptorChain *other) {
  return new QGrpcInterceptorChain(std::move(*other));
}

//  QGrpcInterceptorChain
//      &QGrpcInterceptorChain::operator=(QGrpcInterceptorChain &&other)
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChain *ritual_ZN21QGrpcInterceptorChainaSEOS_(
    QGrpcInterceptorChain *self,
    QGrpcInterceptorChain *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGrpcInterceptorChain::swap(QGrpcInterceptorChain &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChain4swapERS_(
    QGrpcInterceptorChain *self,
    QGrpcInterceptorChain *other) {
  self->swap(*other);
}

//  void QGrpcInterceptorChain::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcInterceptorChain5clearEv(QGrpcInterceptorChain *self) {
  self->clear();
}

//  qsizetype QGrpcInterceptorChain::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK21QGrpcInterceptorChain4sizeEv(
    const QGrpcInterceptorChain *self) {
  return self->size();
}

//  bool QGrpcInterceptorChain::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain7isEmptyEv(
    const QGrpcInterceptorChain *self) {
  return self->isEmpty();
}

//  bool QGrpcInterceptorChain::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain5emptyEv(
    const QGrpcInterceptorChain *self) {
  return self->empty();
}

//  bool QGrpcInterceptorChain::hasHandlerFor(QtGrpc::InterceptorCapability
//      cap) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGrpcInterceptorChain13hasHandlerForEN6QtGrpc21InterceptorCapabilityE(
    const QGrpcInterceptorChain *self,
    QtGrpc::InterceptorCapability cap) {
  return self->hasHandlerFor(cap);
}

//  bool QGrpcInterceptorChain::addImpl(void *interceptor, DeleterFn deleter,
//      QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding> bindings)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGrpcInterceptorChain7addImplEPvPFvS0_E5QSpanIKN13QtGrpcPrivate28InterceptorCapabilityBindingELm18446744073709551615EE(
    QGrpcInterceptorChain *self,
    void *interceptor,
    void *deleter,
    const QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding> *bindings) {
  return self->addImpl(
      interceptor,
      reinterpret_cast<QGrpcInterceptorChain::DeleterFn>(deleter),
      *bindings);
}

//  void QGrpcInterceptorChain::warnNullInterceptor(qsizetype index,
//      qsizetype total) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK21QGrpcInterceptorChain19warnNullInterceptorExx(
    const QGrpcInterceptorChain *self,
    qsizetype index,
    qsizetype total) {
  self->warnNullInterceptor(index, total);
}

//  QGrpcInterceptorChainPrivate *QGrpcInterceptorChain::d_func()
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate *ritual_ZN21QGrpcInterceptorChain6d_funcEv(
    QGrpcInterceptorChain *self) {
  return self->d_func();
}

//  const QGrpcInterceptorChainPrivate *QGrpcInterceptorChain::d_func() const
extern "C" Q_DECL_EXPORT
const QGrpcInterceptorChainPrivate *ritual_ZNK21QGrpcInterceptorChain6d_funcEv(
    const QGrpcInterceptorChain *self) {
  return self->d_func();
}

//  QtGrpc::InterceptorCapabilities QGrpcInterceptorChain::capabilities()
//      const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK21QGrpcInterceptorChain12capabilitiesEv(
    const QGrpcInterceptorChain *self) {
  return static_cast<unsigned long long>(self->capabilities().toInt());
}

//  QtGrpc::InterceptorCapabilities
//      QGrpcInterceptorChain::capabilitiesAt(qsizetype index) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_ZNK21QGrpcInterceptorChain14capabilitiesAtEx(
    const QGrpcInterceptorChain *self,
    qsizetype index) {
  return static_cast<unsigned long long>(
      self->capabilitiesAt(index).toInt());
}

//  Added by hand on 2026-12-06, for QGrpcInterceptorChain.addHelper, the
//  inner step of 'add' and 'set': Qt's 'bool
//  QGrpcInterceptorChain::addImpl(void *interceptor, DeleterFn deleter,
//  QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding> bindings)', as
//  Qt's template 'addHelper<T>' calls it. Python hands the address of the
//  C++ object standing for its interceptor, a function of C as the
//  deleter, and the addresses of the bindings 'extractFrom' gave with their
//  count; Qt copies the bindings, which are laid in a row for it here. Qt
//  calls the deleter with the address of the object when the chain, or the
//  channel that took it, lets go of the interceptor: Python's function
//  removes nothing, it lets go of the interceptor Python kept for Qt.
extern "C" Q_DECL_EXPORT
bool ritual_cute_chain_add(
    QGrpcInterceptorChain *self,
    void *interceptor,
    void *deleter,
    const QtGrpcPrivate::InterceptorCapabilityBinding *const *bindings,
    qsizetype count) {
  QVarLengthArray<QtGrpcPrivate::InterceptorCapabilityBinding, 8> row;
  for (qsizetype i = 0; i < count; ++i)
    row.append(*bindings[i]);
  return self->addImpl(
      interceptor,
      reinterpret_cast<QGrpcInterceptorChain::DeleterFn>(deleter),
      QSpan<const QtGrpcPrivate::InterceptorCapabilityBinding>(
          row.constData(), row.size()));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGrpcInterceptorChainPrivate *
//      QGrpcInterceptorChain::d_ptr
extern "C" Q_DECL_EXPORT
QGrpcInterceptorChainPrivate *ritual_get_21QGrpcInterceptorChain5d_ptr(
    QGrpcInterceptorChain *self) {
  return self->d_ptr;
}

//  writes the data member QGrpcInterceptorChainPrivate *
//      QGrpcInterceptorChain::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_21QGrpcInterceptorChain5d_ptr(
    QGrpcInterceptorChain *self,
    QGrpcInterceptorChainPrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcInterceptorChain, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcInterceptorChain() {
  return new QMetaType(QMetaType::fromType<QGrpcInterceptorChain>());
}
