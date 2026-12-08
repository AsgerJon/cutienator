//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacemanagerengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacemanagerengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlaceManagerEnginePrivate::QPlaceManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
QPlaceManagerEnginePrivate *ritual_ZN26QPlaceManagerEnginePrivateC1Ev() {
  return new QPlaceManagerEnginePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QPlaceManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QPlaceManagerEnginePrivate11managerName(
    QPlaceManagerEnginePrivate *self) {
  return new QString(self->managerName);
}

//  writes the data member QString QPlaceManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceManagerEnginePrivate11managerName(
    QPlaceManagerEnginePrivate *self,
    const QString *value) {
  self->managerName = *value;
}

//  reads the data member int QPlaceManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
int ritual_get_26QPlaceManagerEnginePrivate14managerVersion(
    QPlaceManagerEnginePrivate *self) {
  return self->managerVersion;
}

//  writes the data member int QPlaceManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceManagerEnginePrivate14managerVersion(
    QPlaceManagerEnginePrivate *self,
    int value) {
  self->managerVersion = value;
}

//  reads the data member QPlaceManager * QPlaceManagerEnginePrivate::manager
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_get_26QPlaceManagerEnginePrivate7manager(
    QPlaceManagerEnginePrivate *self) {
  return self->manager;
}

//  writes the data member QPlaceManager *
//      QPlaceManagerEnginePrivate::manager
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlaceManagerEnginePrivate7manager(
    QPlaceManagerEnginePrivate *self,
    QPlaceManager *value) {
  self->manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceManagerEnginePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceManagerEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceManagerEnginePrivate>());
}
