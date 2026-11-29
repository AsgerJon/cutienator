//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitem_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickItemPrivate::ChangeListener::ChangeListener(QQuickItemChangeListene
//      r *l, ChangeTypes t)
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ChangeListener *ritual_ZN17QQuickItemPrivate14ChangeListenerC1EP24QQuickItemChangeListener6QFlagsINS_10ChangeTypeEE(
    QQuickItemChangeListener *l,
    int t) {
  return new QQuickItemPrivate::ChangeListener(
      l,
      QFlags<QQuickItemPrivate::ChangeType>::fromInt(t));
}

//  QQuickItemPrivate::ChangeListener::ChangeListener(QQuickItemChangeListene
//      r *l, QQuickGeometryChange gt)
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ChangeListener *ritual_ZN17QQuickItemPrivate14ChangeListenerC1EP24QQuickItemChangeListener20QQuickGeometryChange(
    QQuickItemChangeListener *l,
    const QQuickGeometryChange *gt) {
  return new QQuickItemPrivate::ChangeListener(l, *gt);
}

//  bool QQuickItemPrivate::ChangeListener::operator==(const ChangeListener
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickItemPrivate14ChangeListenereqERKS0_(
    const QQuickItemPrivate::ChangeListener *self,
    const QQuickItemPrivate::ChangeListener *other) {
  return self->operator==(*other);
}

//  QQuickItemPrivate::ChangeListener::~ChangeListener()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickItemPrivate14ChangeListenerD1Ev(
    QQuickItemPrivate::ChangeListener *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickItemPrivate::ChangeListener::ChangeListener(const
//      QQuickItemPrivate::ChangeListener &other)
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ChangeListener *ritual_ZN17QQuickItemPrivate14ChangeListenerC1ERKS0_(
    const QQuickItemPrivate::ChangeListener *other) {
  return new QQuickItemPrivate::ChangeListener(*other);
}

//  reads the data member QQuickItemChangeListener *
//      QQuickItemPrivate::ChangeListener::listener
extern "C" Q_DECL_EXPORT
QQuickItemChangeListener *ritual_get_17QQuickItemPrivate14ChangeListener8listener(
    QQuickItemPrivate::ChangeListener *self) {
  return self->listener;
}

//  writes the data member QQuickItemChangeListener *
//      QQuickItemPrivate::ChangeListener::listener
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate14ChangeListener8listener(
    QQuickItemPrivate::ChangeListener *self,
    QQuickItemChangeListener *value) {
  self->listener = value;
}

//  reads the data member ChangeTypes
//      QQuickItemPrivate::ChangeListener::types
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate14ChangeListener5types(
    QQuickItemPrivate::ChangeListener *self) {
  return static_cast<int>(self->types.toInt());
}

//  writes the data member ChangeTypes
//      QQuickItemPrivate::ChangeListener::types
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate14ChangeListener5types(
    QQuickItemPrivate::ChangeListener *self,
    int value) {
  self->types = QFlags<QQuickItemPrivate::ChangeType>::fromInt(value);
}

//  reads the data member QQuickGeometryChange
//      QQuickItemPrivate::ChangeListener::gTypes
extern "C" Q_DECL_EXPORT
QQuickGeometryChange *ritual_get_17QQuickItemPrivate14ChangeListener6gTypes(
    QQuickItemPrivate::ChangeListener *self) {
  return &self->gTypes;
}

//  writes the data member QQuickGeometryChange
//      QQuickItemPrivate::ChangeListener::gTypes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate14ChangeListener6gTypes(
    QQuickItemPrivate::ChangeListener *self,
    const QQuickGeometryChange *value) {
  self->gTypes = *value;
}

//  QList<QQuickItemPrivate::ChangeListener>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickItemPrivate::ChangeListener> *ritual_list_make_QQuickItemPrivate__ChangeListener() {
  return new QList<QQuickItemPrivate::ChangeListener>();
}

//  void QList<QQuickItemPrivate::ChangeListener>::append(const
//      QQuickItemPrivate::ChangeListener &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickItemPrivate__ChangeListener(
    QList<QQuickItemPrivate::ChangeListener> *self,
    const QQuickItemPrivate::ChangeListener *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickItemPrivate::ChangeListener>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickItemPrivate__ChangeListener(
    const QList<QQuickItemPrivate::ChangeListener> *self) {
  return self->size();
}

//  const QQuickItemPrivate::ChangeListener
//      &QList<QQuickItemPrivate::ChangeListener>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ChangeListener *ritual_list_at_QQuickItemPrivate__ChangeListener(
    const QList<QQuickItemPrivate::ChangeListener> *self,
    long long index) {
  return new QQuickItemPrivate::ChangeListener(self->at(index));
}

//  QList<QQuickItemPrivate::ChangeListener>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickItemPrivate__ChangeListener(
    QList<QQuickItemPrivate::ChangeListener> *self) {
  delete self;
}
