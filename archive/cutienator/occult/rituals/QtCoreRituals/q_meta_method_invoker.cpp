//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmetaobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>

//  InvokeFailReason QMetaMethodInvoker::invokeImpl(QMetaMethod self_, void
//      *target, Qt::ConnectionType a2, qsizetype paramCount, const void
//      *const *parameters, const char *const *typeNames, const
//      QtPrivate::QMetaTypeInterface *const *metaTypes)
extern "C" Q_DECL_EXPORT
QMetaMethodInvoker::InvokeFailReason ritual_ZN18QMetaMethodInvoker10invokeImplE11QMetaMethodPvN2Qt14ConnectionTypeExPKPKvPKPKcPKPKN9QtPrivate18QMetaTypeInterfaceE(
    const QMetaMethod *self_,
    void *target,
    Qt::ConnectionType a2,
    qsizetype paramCount,
    const void *const *parameters,
    const char *const *typeNames,
    const QtPrivate::QMetaTypeInterface *const *metaTypes) {
  return QMetaMethodInvoker::invokeImpl(
      *self_,
      target,
      a2,
      paramCount,
      parameters,
      typeNames,
      metaTypes);
}

//  QMetaMethodInvoker::~QMetaMethodInvoker()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMetaMethodInvokerD1Ev(QMetaMethodInvoker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMetaMethodInvoker::QMetaMethodInvoker(const QMetaMethodInvoker &other)
extern "C" Q_DECL_EXPORT
QMetaMethodInvoker *ritual_ZN18QMetaMethodInvokerC1ERKS_(
    const QMetaMethodInvoker *other) {
  return new QMetaMethodInvoker(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaMethodInvoker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodInvoker() {
  return new QMetaType(QMetaType::fromType<QMetaMethodInvoker>());
}
