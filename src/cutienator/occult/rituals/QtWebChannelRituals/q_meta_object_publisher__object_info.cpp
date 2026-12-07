//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/private/qmetaobjectpublisher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/qwebchannelabstracttransport.h>
#include <QtCore/qlist.h>

//  QMetaObjectPublisher::ObjectInfo::ObjectInfo(QObject *o)
extern "C" Q_DECL_EXPORT
QMetaObjectPublisher::ObjectInfo *ritual_ZN20QMetaObjectPublisher10ObjectInfoC1EP7QObject(
    QObject *o) {
  return new QMetaObjectPublisher::ObjectInfo(o);
}

//  reads the data member QObject * QMetaObjectPublisher::ObjectInfo::object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_20QMetaObjectPublisher10ObjectInfo6object(
    QMetaObjectPublisher::ObjectInfo *self) {
  return self->object;
}

//  writes the data member QObject * QMetaObjectPublisher::ObjectInfo::object
extern "C" Q_DECL_EXPORT
void ritual_set_20QMetaObjectPublisher10ObjectInfo6object(
    QMetaObjectPublisher::ObjectInfo *self,
    QObject *value) {
  self->object = value;
}

//  reads the data member QList<QWebChannelAbstractTransport *>
//      QMetaObjectPublisher::ObjectInfo::transports
extern "C" Q_DECL_EXPORT
QList<QWebChannelAbstractTransport *> *ritual_get_20QMetaObjectPublisher10ObjectInfo10transports(
    QMetaObjectPublisher::ObjectInfo *self) {
  return &self->transports;
}

//  writes the data member QList<QWebChannelAbstractTransport *>
//      QMetaObjectPublisher::ObjectInfo::transports
extern "C" Q_DECL_EXPORT
void ritual_set_20QMetaObjectPublisher10ObjectInfo10transports(
    QMetaObjectPublisher::ObjectInfo *self,
    const QList<QWebChannelAbstractTransport *> *value) {
  self->transports = *value;
}

//  reads the data member bool
//      QMetaObjectPublisher::ObjectInfo::isBeingWrapped
extern "C" Q_DECL_EXPORT
bool ritual_get_20QMetaObjectPublisher10ObjectInfo14isBeingWrapped(
    QMetaObjectPublisher::ObjectInfo *self) {
  return self->isBeingWrapped;
}

//  writes the data member bool
//      QMetaObjectPublisher::ObjectInfo::isBeingWrapped
extern "C" Q_DECL_EXPORT
void ritual_set_20QMetaObjectPublisher10ObjectInfo14isBeingWrapped(
    QMetaObjectPublisher::ObjectInfo *self,
    bool value) {
  self->isBeingWrapped = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMetaObjectPublisher::ObjectInfo::~ObjectInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMetaObjectPublisher10ObjectInfoD1Ev(
    QMetaObjectPublisher::ObjectInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaObjectPublisher::ObjectInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObjectPublisher_ObjectInfo() {
  return new QMetaType(QMetaType::fromType<QMetaObjectPublisher::ObjectInfo>());
}
