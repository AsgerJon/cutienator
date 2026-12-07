//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginepermission_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginepermission_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QWebEnginePermissionPrivate::QWebEnginePermissionPrivate()
extern "C" Q_DECL_EXPORT
QWebEnginePermissionPrivate *ritual_ZN27QWebEnginePermissionPrivateC1Ev() {
  return new QWebEnginePermissionPrivate();
}

//  QWebEnginePermissionPrivate::QWebEnginePermissionPrivate(const QUrl &a0,
//      QWebEnginePermission::PermissionType a1,
//      QtWebEngineCore::ProfileAdapter *a2, int a3, const std::string &a4)
extern "C" Q_DECL_EXPORT
QWebEnginePermissionPrivate *ritual_ZN27QWebEnginePermissionPrivateC1ERK4QUrlN20QWebEnginePermission14PermissionTypeEPN15QtWebEngineCore14ProfileAdapterEiRKNSt7__cxx1112basic_stringIcSt11char_traitsIcESaIcEEE(
    const QUrl *a0,
    QWebEnginePermission::PermissionType a1,
    QtWebEngineCore::ProfileAdapter *a2,
    int a3,
    const std::string *a4) {
  return new QWebEnginePermissionPrivate(*a0, a1, a2, a3, *a4);
}

//  QWebEnginePermissionPrivate::~QWebEnginePermissionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QWebEnginePermissionPrivateD1Ev(
    QWebEnginePermissionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEnginePermissionPrivate::QWebEnginePermissionPrivate(const
//      QWebEnginePermissionPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEnginePermissionPrivate *ritual_ZN27QWebEnginePermissionPrivateC1ERKS_(
    const QWebEnginePermissionPrivate *other) {
  return new QWebEnginePermissionPrivate(*other);
}

//  reads the data member QUrl QWebEnginePermissionPrivate::origin
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_27QWebEnginePermissionPrivate6origin(
    QWebEnginePermissionPrivate *self) {
  return &self->origin;
}

//  writes the data member QUrl QWebEnginePermissionPrivate::origin
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEnginePermissionPrivate6origin(
    QWebEnginePermissionPrivate *self,
    const QUrl *value) {
  self->origin = *value;
}

//  reads the data member QWebEnginePermission::PermissionType
//      QWebEnginePermissionPrivate::permissionType
extern "C" Q_DECL_EXPORT
QWebEnginePermission::PermissionType ritual_get_27QWebEnginePermissionPrivate14permissionType(
    QWebEnginePermissionPrivate *self) {
  return self->permissionType;
}

//  writes the data member QWebEnginePermission::PermissionType
//      QWebEnginePermissionPrivate::permissionType
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEnginePermissionPrivate14permissionType(
    QWebEnginePermissionPrivate *self,
    QWebEnginePermission::PermissionType value) {
  self->permissionType = value;
}

//  reads the data member int QWebEnginePermissionPrivate::childId
extern "C" Q_DECL_EXPORT
int ritual_get_27QWebEnginePermissionPrivate7childId(
    QWebEnginePermissionPrivate *self) {
  return self->childId;
}

//  writes the data member int QWebEnginePermissionPrivate::childId
extern "C" Q_DECL_EXPORT
void ritual_set_27QWebEnginePermissionPrivate7childId(
    QWebEnginePermissionPrivate *self,
    int value) {
  self->childId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEnginePermissionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEnginePermissionPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEnginePermissionPrivate>());
}
