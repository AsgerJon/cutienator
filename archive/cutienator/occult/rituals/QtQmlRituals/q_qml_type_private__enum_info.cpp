//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlTypePrivate::EnumInfo::EnumInfo()
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::EnumInfo *ritual_ZN15QQmlTypePrivate8EnumInfoC1Ev() {
  return new QQmlTypePrivate::EnumInfo();
}

//  reads the data member QStringList QQmlTypePrivate::EnumInfo::path
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_15QQmlTypePrivate8EnumInfo4path(
    QQmlTypePrivate::EnumInfo *self) {
  return &self->path;
}

//  writes the data member QStringList QQmlTypePrivate::EnumInfo::path
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo4path(
    QQmlTypePrivate::EnumInfo *self,
    const QList<QString> *value) {
  self->path = *value;
}

//  reads the data member QString QQmlTypePrivate::EnumInfo::metaObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlTypePrivate8EnumInfo14metaObjectName(
    QQmlTypePrivate::EnumInfo *self) {
  return new QString(self->metaObjectName);
}

//  writes the data member QString QQmlTypePrivate::EnumInfo::metaObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo14metaObjectName(
    QQmlTypePrivate::EnumInfo *self,
    const QString *value) {
  self->metaObjectName = *value;
}

//  reads the data member QString QQmlTypePrivate::EnumInfo::enumName
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlTypePrivate8EnumInfo8enumName(
    QQmlTypePrivate::EnumInfo *self) {
  return new QString(self->enumName);
}

//  writes the data member QString QQmlTypePrivate::EnumInfo::enumName
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo8enumName(
    QQmlTypePrivate::EnumInfo *self,
    const QString *value) {
  self->enumName = *value;
}

//  reads the data member QString QQmlTypePrivate::EnumInfo::enumKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlTypePrivate8EnumInfo7enumKey(
    QQmlTypePrivate::EnumInfo *self) {
  return new QString(self->enumKey);
}

//  writes the data member QString QQmlTypePrivate::EnumInfo::enumKey
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo7enumKey(
    QQmlTypePrivate::EnumInfo *self,
    const QString *value) {
  self->enumKey = *value;
}

//  reads the data member QString QQmlTypePrivate::EnumInfo::metaEnumScope
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlTypePrivate8EnumInfo13metaEnumScope(
    QQmlTypePrivate::EnumInfo *self) {
  return new QString(self->metaEnumScope);
}

//  writes the data member QString QQmlTypePrivate::EnumInfo::metaEnumScope
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo13metaEnumScope(
    QQmlTypePrivate::EnumInfo *self,
    const QString *value) {
  self->metaEnumScope = *value;
}

//  reads the data member bool QQmlTypePrivate::EnumInfo::scoped
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlTypePrivate8EnumInfo6scoped(
    QQmlTypePrivate::EnumInfo *self) {
  return self->scoped;
}

//  writes the data member bool QQmlTypePrivate::EnumInfo::scoped
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate8EnumInfo6scoped(
    QQmlTypePrivate::EnumInfo *self,
    bool value) {
  self->scoped = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlTypePrivate::EnumInfo::~EnumInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTypePrivate8EnumInfoD1Ev(
    QQmlTypePrivate::EnumInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypePrivate::EnumInfo, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypePrivate_EnumInfo() {
  return new QMetaType(QMetaType::fromType<QQmlTypePrivate::EnumInfo>());
}
