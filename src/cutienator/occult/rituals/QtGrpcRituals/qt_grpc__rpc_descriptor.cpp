//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qtgrpcnamespace.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qtgrpcnamespace.h>
#include <QtCore/qdebug.h>

//  bool operator==(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpceqERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpcneERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpcltERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpcgtERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpcleERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const RpcDescriptor &lhs, const RpcDescriptor &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QtGrpcgeERKNS_13RpcDescriptorES2_(
    const QtGrpc::RpcDescriptor *lhs,
    const QtGrpc::RpcDescriptor *rhs) {
  return operator>=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const RpcDescriptor &description)
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZN6QtGrpclsE6QDebugRKNS_13RpcDescriptorE(
    const QDebug *debug,
    const QtGrpc::RpcDescriptor *description) {
  return new QDebug(operator<<(*debug, *description));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QtGrpc::RpcDescriptor::~RpcDescriptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QtGrpc13RpcDescriptorD1Ev(QtGrpc::RpcDescriptor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlatin1stringview.h>

//  QtGrpc::RpcDescriptor::RpcDescriptor()
extern "C" Q_DECL_EXPORT
QtGrpc::RpcDescriptor *ritual_ZN6QtGrpc13RpcDescriptorC1Ev() {
  return new QtGrpc::RpcDescriptor();
}

//  QtGrpc::RpcDescriptor::RpcDescriptor(const QtGrpc::RpcDescriptor &other)
extern "C" Q_DECL_EXPORT
QtGrpc::RpcDescriptor *ritual_ZN6QtGrpc13RpcDescriptorC1ERKS0_(
    const QtGrpc::RpcDescriptor *other) {
  return new QtGrpc::RpcDescriptor(*other);
}

//  reads the data member QLatin1StringView QtGrpc::RpcDescriptor::service
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_get_6QtGrpc13RpcDescriptor7service(
    QtGrpc::RpcDescriptor *self) {
  return &self->service;
}

//  writes the data member QLatin1StringView QtGrpc::RpcDescriptor::service
extern "C" Q_DECL_EXPORT
void ritual_set_6QtGrpc13RpcDescriptor7service(
    QtGrpc::RpcDescriptor *self,
    const QLatin1String *value) {
  self->service = *value;
}

//  reads the data member QLatin1StringView QtGrpc::RpcDescriptor::method
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_get_6QtGrpc13RpcDescriptor6method(
    QtGrpc::RpcDescriptor *self) {
  return &self->method;
}

//  writes the data member QLatin1StringView QtGrpc::RpcDescriptor::method
extern "C" Q_DECL_EXPORT
void ritual_set_6QtGrpc13RpcDescriptor6method(
    QtGrpc::RpcDescriptor *self,
    const QLatin1String *value) {
  self->method = *value;
}

//  reads the data member RpcType QtGrpc::RpcDescriptor::type
extern "C" Q_DECL_EXPORT
QtGrpc::RpcType ritual_get_6QtGrpc13RpcDescriptor4type(
    QtGrpc::RpcDescriptor *self) {
  return self->type;
}

//  writes the data member RpcType QtGrpc::RpcDescriptor::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QtGrpc13RpcDescriptor4type(
    QtGrpc::RpcDescriptor *self,
    QtGrpc::RpcType value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtGrpc::RpcDescriptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtGrpc_RpcDescriptor() {
  return new QMetaType(QMetaType::fromType<QtGrpc::RpcDescriptor>());
}
