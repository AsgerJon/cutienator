//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QXmlSimpleReaderPrivate::ExternEntity::ExternEntity()
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::ExternEntity *ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityC1Ev() {
  return new QXmlSimpleReaderPrivate::ExternEntity();
}

//  QXmlSimpleReaderPrivate::ExternEntity::ExternEntity(const QString &p,
//      const QString &s, const QString &n)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::ExternEntity *ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityC1ERK7QStringS3_S3_(
    const QString *p,
    const QString *s,
    const QString *n) {
  return new QXmlSimpleReaderPrivate::ExternEntity(*p, *s, *n);
}

//  reads the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::publicId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8publicId(
    QXmlSimpleReaderPrivate::ExternEntity *self) {
  return new QString(self->publicId);
}

//  writes the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8publicId(
    QXmlSimpleReaderPrivate::ExternEntity *self,
    const QString *value) {
  self->publicId = *value;
}

//  reads the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::systemId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8systemId(
    QXmlSimpleReaderPrivate::ExternEntity *self) {
  return new QString(self->systemId);
}

//  writes the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8systemId(
    QXmlSimpleReaderPrivate::ExternEntity *self,
    const QString *value) {
  self->systemId = *value;
}

//  reads the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::notation
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8notation(
    QXmlSimpleReaderPrivate::ExternEntity *self) {
  return new QString(self->notation);
}

//  writes the data member QString
//      QXmlSimpleReaderPrivate::ExternEntity::notation
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8notation(
    QXmlSimpleReaderPrivate::ExternEntity *self,
    const QString *value) {
  self->notation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlSimpleReaderPrivate::ExternEntity::~ExternEntity()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityD1Ev(
    QXmlSimpleReaderPrivate::ExternEntity *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlSimpleReaderPrivate::ExternEntity, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReaderPrivate_ExternEntity() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReaderPrivate::ExternEntity>());
}
