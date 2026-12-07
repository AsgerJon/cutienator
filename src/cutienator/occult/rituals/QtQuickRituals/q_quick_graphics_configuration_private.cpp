//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickgraphicsconfiguration_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickgraphicsconfiguration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickGraphicsConfigurationPrivate
//      *QQuickGraphicsConfigurationPrivate::get(QQuickGraphicsConfiguration
//      *p)
extern "C" Q_DECL_EXPORT
QQuickGraphicsConfigurationPrivate *ritual_ZN34QQuickGraphicsConfigurationPrivate3getEP27QQuickGraphicsConfiguration(
    QQuickGraphicsConfiguration *p) {
  return QQuickGraphicsConfigurationPrivate::get(p);
}

//  const QQuickGraphicsConfigurationPrivate
//      *QQuickGraphicsConfigurationPrivate::get(const
//      QQuickGraphicsConfiguration *p)
extern "C" Q_DECL_EXPORT
const QQuickGraphicsConfigurationPrivate *ritual_ZN34QQuickGraphicsConfigurationPrivate3getEPK27QQuickGraphicsConfiguration(
    const QQuickGraphicsConfiguration *p) {
  return QQuickGraphicsConfigurationPrivate::get(p);
}

//  QQuickGraphicsConfigurationPrivate::QQuickGraphicsConfigurationPrivate()
extern "C" Q_DECL_EXPORT
QQuickGraphicsConfigurationPrivate *ritual_ZN34QQuickGraphicsConfigurationPrivateC1Ev() {
  return new QQuickGraphicsConfigurationPrivate();
}

//  QQuickGraphicsConfigurationPrivate::QQuickGraphicsConfigurationPrivate(co
//      nst QQuickGraphicsConfigurationPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickGraphicsConfigurationPrivate *ritual_ZN34QQuickGraphicsConfigurationPrivateC1ERKS_(
    const QQuickGraphicsConfigurationPrivate *other) {
  return new QQuickGraphicsConfigurationPrivate(*other);
}

//  QQuickGraphicsConfigurationPrivate::~QQuickGraphicsConfigurationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QQuickGraphicsConfigurationPrivateD1Ev(
    QQuickGraphicsConfigurationPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QAtomicInt QQuickGraphicsConfigurationPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_34QQuickGraphicsConfigurationPrivate3ref(
    QQuickGraphicsConfigurationPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QQuickGraphicsConfigurationPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickGraphicsConfigurationPrivate3ref(
    QQuickGraphicsConfigurationPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QByteArrayList
//      QQuickGraphicsConfigurationPrivate::deviceExtensions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_34QQuickGraphicsConfigurationPrivate16deviceExtensions(
    QQuickGraphicsConfigurationPrivate *self) {
  return &self->deviceExtensions;
}

//  writes the data member QByteArrayList
//      QQuickGraphicsConfigurationPrivate::deviceExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickGraphicsConfigurationPrivate16deviceExtensions(
    QQuickGraphicsConfigurationPrivate *self,
    const QList<QByteArray> *value) {
  self->deviceExtensions = *value;
}

//  reads the data member Flags QQuickGraphicsConfigurationPrivate::flags
extern "C" Q_DECL_EXPORT
int ritual_get_34QQuickGraphicsConfigurationPrivate5flags(
    QQuickGraphicsConfigurationPrivate *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QQuickGraphicsConfigurationPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickGraphicsConfigurationPrivate5flags(
    QQuickGraphicsConfigurationPrivate *self,
    int value) {
  self->flags = QFlags<QQuickGraphicsConfigurationPrivate::Flag>::fromInt(value);
}

//  reads the data member QString
//      QQuickGraphicsConfigurationPrivate::pipelineCacheSaveFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_34QQuickGraphicsConfigurationPrivate21pipelineCacheSaveFile(
    QQuickGraphicsConfigurationPrivate *self) {
  return new QString(self->pipelineCacheSaveFile);
}

//  writes the data member QString
//      QQuickGraphicsConfigurationPrivate::pipelineCacheSaveFile
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickGraphicsConfigurationPrivate21pipelineCacheSaveFile(
    QQuickGraphicsConfigurationPrivate *self,
    const QString *value) {
  self->pipelineCacheSaveFile = *value;
}

//  reads the data member QString
//      QQuickGraphicsConfigurationPrivate::pipelineCacheLoadFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_34QQuickGraphicsConfigurationPrivate21pipelineCacheLoadFile(
    QQuickGraphicsConfigurationPrivate *self) {
  return new QString(self->pipelineCacheLoadFile);
}

//  writes the data member QString
//      QQuickGraphicsConfigurationPrivate::pipelineCacheLoadFile
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickGraphicsConfigurationPrivate21pipelineCacheLoadFile(
    QQuickGraphicsConfigurationPrivate *self,
    const QString *value) {
  self->pipelineCacheLoadFile = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGraphicsConfigurationPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphicsConfigurationPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickGraphicsConfigurationPrivate>());
}
