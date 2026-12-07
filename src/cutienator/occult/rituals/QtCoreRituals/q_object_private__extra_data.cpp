//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QObjectPrivate::ExtraData::ExtraData(QObjectPrivate *ptr)
extern "C" Q_DECL_EXPORT
QObjectPrivate::ExtraData *ritual_ZN14QObjectPrivate9ExtraDataC1EPS_(
    QObjectPrivate *ptr) {
  return new QObjectPrivate::ExtraData(ptr);
}

//  void QObjectPrivate::ExtraData::setObjectNameForwarder(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate9ExtraData22setObjectNameForwarderERK7QString(
    QObjectPrivate::ExtraData *self,
    const QString *name) {
  self->setObjectNameForwarder(*name);
}

//  void QObjectPrivate::ExtraData::nameChangedForwarder(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate9ExtraData20nameChangedForwarderERK7QString(
    QObjectPrivate::ExtraData *self,
    const QString *name) {
  self->nameChangedForwarder(*name);
}

//  size_t QObjectPrivate::ExtraData::_qt_property_objectName_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN14QObjectPrivate9ExtraData30_qt_property_objectName_offsetEv() {
  return QObjectPrivate::ExtraData::_qt_property_objectName_offset();
}

//  QObjectPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate9ExtraDataD1Ev(
    QObjectPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QObjectPrivate::ExtraData::ExtraData(const QObjectPrivate::ExtraData
//      &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::ExtraData *ritual_ZN14QObjectPrivate9ExtraDataC1ERKS0_(
    const QObjectPrivate::ExtraData *other) {
  return new QObjectPrivate::ExtraData(*other);
}

//  reads the data member QList<QByteArray>
//      QObjectPrivate::ExtraData::propertyNames
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_14QObjectPrivate9ExtraData13propertyNames(
    QObjectPrivate::ExtraData *self) {
  return &self->propertyNames;
}

//  writes the data member QList<QByteArray>
//      QObjectPrivate::ExtraData::propertyNames
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate9ExtraData13propertyNames(
    QObjectPrivate::ExtraData *self,
    const QList<QByteArray> *value) {
  self->propertyNames = *value;
}

//  reads the data member QList<QVariant>
//      QObjectPrivate::ExtraData::propertyValues
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_14QObjectPrivate9ExtraData14propertyValues(
    QObjectPrivate::ExtraData *self) {
  return &self->propertyValues;
}

//  writes the data member QList<QVariant>
//      QObjectPrivate::ExtraData::propertyValues
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate9ExtraData14propertyValues(
    QObjectPrivate::ExtraData *self,
    const QList<QVariant> *value) {
  self->propertyValues = *value;
}

//  reads the data member QList<Qt::TimerId>
//      QObjectPrivate::ExtraData::runningTimers
extern "C" Q_DECL_EXPORT
QList<Qt::TimerId> *ritual_get_14QObjectPrivate9ExtraData13runningTimers(
    QObjectPrivate::ExtraData *self) {
  return &self->runningTimers;
}

//  writes the data member QList<Qt::TimerId>
//      QObjectPrivate::ExtraData::runningTimers
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate9ExtraData13runningTimers(
    QObjectPrivate::ExtraData *self,
    const QList<Qt::TimerId> *value) {
  self->runningTimers = *value;
}

//  reads the data member QObjectPrivate * QObjectPrivate::ExtraData::parent
extern "C" Q_DECL_EXPORT
QObjectPrivate *ritual_get_14QObjectPrivate9ExtraData6parent(
    QObjectPrivate::ExtraData *self) {
  return self->parent;
}

//  writes the data member QObjectPrivate * QObjectPrivate::ExtraData::parent
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate9ExtraData6parent(
    QObjectPrivate::ExtraData *self,
    QObjectPrivate *value) {
  self->parent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectPrivate::ExtraData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QObjectPrivate::ExtraData>());
}
