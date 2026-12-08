//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypePrivate::ProxyMetaObjects::~ProxyMetaObjects()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsD1Ev(
    QQmlTypePrivate::ProxyMetaObjects *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlproxymetaobject_p.h>
#include <QtCore/qlist.h>

//  QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects()
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::ProxyMetaObjects *ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsC1Ev() {
  return new QQmlTypePrivate::ProxyMetaObjects();
}

//  QQmlTypePrivate::ProxyMetaObjects::ProxyMetaObjects(const
//      QQmlTypePrivate::ProxyMetaObjects &other)
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::ProxyMetaObjects *ritual_ZN15QQmlTypePrivate16ProxyMetaObjectsC1ERKS0_(
    const QQmlTypePrivate::ProxyMetaObjects *other) {
  return new QQmlTypePrivate::ProxyMetaObjects(*other);
}

//  reads the data member QList<QQmlProxyMetaObject::ProxyData>
//      QQmlTypePrivate::ProxyMetaObjects::data
extern "C" Q_DECL_EXPORT
QList<QQmlProxyMetaObject::ProxyData> *ritual_get_15QQmlTypePrivate16ProxyMetaObjects4data(
    QQmlTypePrivate::ProxyMetaObjects *self) {
  return &self->data;
}

//  writes the data member QList<QQmlProxyMetaObject::ProxyData>
//      QQmlTypePrivate::ProxyMetaObjects::data
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate16ProxyMetaObjects4data(
    QQmlTypePrivate::ProxyMetaObjects *self,
    const QList<QQmlProxyMetaObject::ProxyData> *value) {
  self->data = *value;
}

//  reads the data member bool
//      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate16ProxyMetaObjects28containsRevisionedAttributes(
    QQmlTypePrivate::ProxyMetaObjects *self) {
  return self->containsRevisionedAttributes;
}

//  writes the data member bool
//      QQmlTypePrivate::ProxyMetaObjects::containsRevisionedAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate16ProxyMetaObjects28containsRevisionedAttributes(
    QQmlTypePrivate::ProxyMetaObjects *self,
    bool value) {
  self->containsRevisionedAttributes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypePrivate::ProxyMetaObjects, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypePrivate_ProxyMetaObjects() {
  return new QMetaType(QMetaType::fromType<QQmlTypePrivate::ProxyMetaObjects>());
}
