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
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbusextratypes.h>

//  QSpiObjectReference::QSpiObjectReference(const QDBusConnection
//      &connection, const QDBusObjectPath &path)
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_ZN19QSpiObjectReferenceC1ERK15QDBusConnectionRK15QDBusObjectPath(
    const QDBusConnection *connection,
    const QDBusObjectPath *path) {
  return new QSpiObjectReference(*connection, *path);
}

//  QSpiObjectReference::~QSpiObjectReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSpiObjectReferenceD1Ev(QSpiObjectReference *self) {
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
#include <QtCore/qlist.h>

//  QSpiObjectReference::QSpiObjectReference(const QSpiObjectReference
//      &other)
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_ZN19QSpiObjectReferenceC1ERKS_(
    const QSpiObjectReference *other) {
  return new QSpiObjectReference(*other);
}

//  reads the data member QString QSpiObjectReference::service
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QSpiObjectReference7service(
    QSpiObjectReference *self) {
  return new QString(self->service);
}

//  writes the data member QString QSpiObjectReference::service
extern "C" Q_DECL_EXPORT
void ritual_set_19QSpiObjectReference7service(
    QSpiObjectReference *self,
    const QString *value) {
  self->service = *value;
}

//  reads the data member QDBusObjectPath QSpiObjectReference::path
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_get_19QSpiObjectReference4path(
    QSpiObjectReference *self) {
  return &self->path;
}

//  writes the data member QDBusObjectPath QSpiObjectReference::path
extern "C" Q_DECL_EXPORT
void ritual_set_19QSpiObjectReference4path(
    QSpiObjectReference *self,
    const QDBusObjectPath *value) {
  self->path = *value;
}

//  QList<QSpiObjectReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QSpiObjectReference> *ritual_list_make_QSpiObjectReference() {
  return new QList<QSpiObjectReference>();
}

//  void QList<QSpiObjectReference>::append(const QSpiObjectReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSpiObjectReference(
    QList<QSpiObjectReference> *self,
    const QSpiObjectReference *element) {
  self->append(*element);
}

//  qsizetype QList<QSpiObjectReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSpiObjectReference(
    const QList<QSpiObjectReference> *self) {
  return self->size();
}

//  const QSpiObjectReference &QList<QSpiObjectReference>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSpiObjectReference *ritual_list_at_QSpiObjectReference(
    const QList<QSpiObjectReference> *self,
    long long index) {
  return new QSpiObjectReference(self->at(index));
}

//  QList<QSpiObjectReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSpiObjectReference(QList<QSpiObjectReference> *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
