//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QSpiAccessibleCacheItem::~QSpiAccessibleCacheItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSpiAccessibleCacheItemD1Ev(QSpiAccessibleCacheItem *self) {
  delete self;
}

//  QList<QSpiAccessibleCacheItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QSpiAccessibleCacheItem> *ritual_list_make_QSpiAccessibleCacheItem() {
  return new QList<QSpiAccessibleCacheItem>();
}

//  void QList<QSpiAccessibleCacheItem>::append(const QSpiAccessibleCacheItem
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSpiAccessibleCacheItem(
    QList<QSpiAccessibleCacheItem> *self,
    const QSpiAccessibleCacheItem *element) {
  self->append(*element);
}

//  qsizetype QList<QSpiAccessibleCacheItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSpiAccessibleCacheItem(
    const QList<QSpiAccessibleCacheItem> *self) {
  return self->size();
}

//  const QSpiAccessibleCacheItem
//      &QList<QSpiAccessibleCacheItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSpiAccessibleCacheItem *ritual_list_at_QSpiAccessibleCacheItem(
    const QList<QSpiAccessibleCacheItem> *self,
    long long index) {
  return new QSpiAccessibleCacheItem(self->at(index));
}

//  QList<QSpiAccessibleCacheItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSpiAccessibleCacheItem(
    QList<QSpiAccessibleCacheItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtCore/qstring.h>

//  QSpiAccessibleCacheItem::QSpiAccessibleCacheItem(const
//      QSpiAccessibleCacheItem &other)
extern "C" Q_DECL_EXPORT
QSpiAccessibleCacheItem *ritual_ZN23QSpiAccessibleCacheItemC1ERKS_(
    const QSpiAccessibleCacheItem *other) {
  return new QSpiAccessibleCacheItem(*other);
}

//  reads the data member QSpiObjectReference QSpiAccessibleCacheItem::path
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_get_23QSpiAccessibleCacheItem4path(
    QSpiAccessibleCacheItem *self) {
  return &self->path;
}

//  writes the data member QSpiObjectReference QSpiAccessibleCacheItem::path
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem4path(
    QSpiAccessibleCacheItem *self,
    const QSpiObjectReference *value) {
  self->path = *value;
}

//  reads the data member QSpiObjectReference
//      QSpiAccessibleCacheItem::application
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_get_23QSpiAccessibleCacheItem11application(
    QSpiAccessibleCacheItem *self) {
  return &self->application;
}

//  writes the data member QSpiObjectReference
//      QSpiAccessibleCacheItem::application
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem11application(
    QSpiAccessibleCacheItem *self,
    const QSpiObjectReference *value) {
  self->application = *value;
}

//  reads the data member QSpiObjectReference QSpiAccessibleCacheItem::parent
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_get_23QSpiAccessibleCacheItem6parent(
    QSpiAccessibleCacheItem *self) {
  return &self->parent;
}

//  writes the data member QSpiObjectReference
//      QSpiAccessibleCacheItem::parent
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem6parent(
    QSpiAccessibleCacheItem *self,
    const QSpiObjectReference *value) {
  self->parent = *value;
}

//  reads the data member QSpiObjectReferenceArray
//      QSpiAccessibleCacheItem::children
extern "C" Q_DECL_EXPORT
QList<QSpiObjectReference> *ritual_get_23QSpiAccessibleCacheItem8children(
    QSpiAccessibleCacheItem *self) {
  return &self->children;
}

//  writes the data member QSpiObjectReferenceArray
//      QSpiAccessibleCacheItem::children
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem8children(
    QSpiAccessibleCacheItem *self,
    const QList<QSpiObjectReference> *value) {
  self->children = *value;
}

//  reads the data member QStringList
//      QSpiAccessibleCacheItem::supportedInterfaces
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QSpiAccessibleCacheItem19supportedInterfaces(
    QSpiAccessibleCacheItem *self) {
  return &self->supportedInterfaces;
}

//  writes the data member QStringList
//      QSpiAccessibleCacheItem::supportedInterfaces
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem19supportedInterfaces(
    QSpiAccessibleCacheItem *self,
    const QList<QString> *value) {
  self->supportedInterfaces = *value;
}

//  reads the data member QString QSpiAccessibleCacheItem::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QSpiAccessibleCacheItem4name(
    QSpiAccessibleCacheItem *self) {
  return new QString(self->name);
}

//  writes the data member QString QSpiAccessibleCacheItem::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem4name(
    QSpiAccessibleCacheItem *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member uint QSpiAccessibleCacheItem::role
extern "C" Q_DECL_EXPORT
uint ritual_get_23QSpiAccessibleCacheItem4role(
    QSpiAccessibleCacheItem *self) {
  return self->role;
}

//  writes the data member uint QSpiAccessibleCacheItem::role
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem4role(
    QSpiAccessibleCacheItem *self,
    uint value) {
  self->role = value;
}

//  reads the data member QString QSpiAccessibleCacheItem::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QSpiAccessibleCacheItem11description(
    QSpiAccessibleCacheItem *self) {
  return new QString(self->description);
}

//  writes the data member QString QSpiAccessibleCacheItem::description
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem11description(
    QSpiAccessibleCacheItem *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member QSpiUIntList QSpiAccessibleCacheItem::state
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_23QSpiAccessibleCacheItem5state(
    QSpiAccessibleCacheItem *self) {
  return &self->state;
}

//  writes the data member QSpiUIntList QSpiAccessibleCacheItem::state
extern "C" Q_DECL_EXPORT
void ritual_set_23QSpiAccessibleCacheItem5state(
    QSpiAccessibleCacheItem *self,
    const QList<unsigned int> *value) {
  self->state = *value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
