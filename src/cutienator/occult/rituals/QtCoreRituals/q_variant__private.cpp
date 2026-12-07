//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qvariant.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 4. Kept as it is when the
//  generator runs again.
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qvariant_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QVariant::Private::canUseInternalSpace(const
//      QtPrivate::QMetaTypeInterface *type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QVariant7Private19canUseInternalSpaceEPKN9QtPrivate18QMetaTypeInterfaceE(
    const QtPrivate::QMetaTypeInterface *type) {
  return QVariant::Private::canUseInternalSpace(type);
}

//  QVariant::Private::Private()
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_ZN8QVariant7PrivateC1Ev() {
  return new QVariant::Private();
}

//  QVariant::Private::Private(const QtPrivate::QMetaTypeInterface *iface)
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_ZN8QVariant7PrivateC1EPKN9QtPrivate18QMetaTypeInterfaceE(
    const QtPrivate::QMetaTypeInterface *iface) {
  return new QVariant::Private(iface);
}

//  const void *QVariant::Private::storage() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK8QVariant7Private7storageEv(
    const QVariant::Private *self) {
  return self->storage();
}

//  const QtPrivate::QMetaTypeInterface *QVariant::Private::typeInterface()
//      const
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_ZNK8QVariant7Private13typeInterfaceEv(
    const QVariant::Private *self) {
  return self->typeInterface();
}

//  QMetaType QVariant::Private::type() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK8QVariant7Private4typeEv(
    const QVariant::Private *self) {
  return new QMetaType(self->type());
}

//  QVariant::Private::~Private()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QVariant7PrivateD1Ev(QVariant::Private *self) {
  delete self;
}

//  const int &QVariant::Private::get<int>() const
extern "C" Q_DECL_EXPORT
const int *ritual_ZNK8QVariant7Private3getIiEERKT_v(
    const QVariant::Private *self) {
  return &(self->get<int>());
}

//  const double &QVariant::Private::get<double>() const
extern "C" Q_DECL_EXPORT
const double *ritual_ZNK8QVariant7Private3getIdEERKT_v(
    const QVariant::Private *self) {
  return &(self->get<double>());
}

//  const bool &QVariant::Private::get<bool>() const
extern "C" Q_DECL_EXPORT
const bool *ritual_ZNK8QVariant7Private3getIbEERKT_v(
    const QVariant::Private *self) {
  return &(self->get<bool>());
}

//  const QString &QVariant::Private::get<QString>() const
extern "C" Q_DECL_EXPORT
const QString *ritual_ZNK8QVariant7Private3getI7QStringEERKT_v(
    const QVariant::Private *self) {
  return &(self->get<QString>());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVariant::Private::Private(const QVariant::Private &other)
extern "C" Q_DECL_EXPORT
QVariant::Private *ritual_ZN8QVariant7PrivateC1ERKS0_(
    const QVariant::Private *other) {
  return new QVariant::Private(*other);
}

//  reads the data member quintptr QVariant::Private::is_shared
extern "C" Q_DECL_EXPORT
quintptr ritual_get_8QVariant7Private9is_shared(QVariant::Private *self) {
  return self->is_shared;
}

//  writes the data member quintptr QVariant::Private::is_shared
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant7Private9is_shared(
    QVariant::Private *self,
    quintptr value) {
  self->is_shared = value;
}

//  reads the data member quintptr QVariant::Private::is_null
extern "C" Q_DECL_EXPORT
quintptr ritual_get_8QVariant7Private7is_null(QVariant::Private *self) {
  return self->is_null;
}

//  writes the data member quintptr QVariant::Private::is_null
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant7Private7is_null(
    QVariant::Private *self,
    quintptr value) {
  self->is_null = value;
}

//  reads the data member quintptr QVariant::Private::packedType
extern "C" Q_DECL_EXPORT
quintptr ritual_get_8QVariant7Private10packedType(QVariant::Private *self) {
  return self->packedType;
}

//  writes the data member quintptr QVariant::Private::packedType
extern "C" Q_DECL_EXPORT
void ritual_set_8QVariant7Private10packedType(
    QVariant::Private *self,
    quintptr value) {
  self->packedType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QVariant::Private, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVariant_Private() {
  return new QMetaType(QMetaType::fromType<QVariant::Private>());
}
