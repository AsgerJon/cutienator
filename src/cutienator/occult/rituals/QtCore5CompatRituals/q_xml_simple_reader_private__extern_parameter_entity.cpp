//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QXmlSimpleReaderPrivate::ExternParameterEntity::ExternParameterEntity()
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::ExternParameterEntity *ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityC1Ev() {
  return new QXmlSimpleReaderPrivate::ExternParameterEntity();
}

//  QXmlSimpleReaderPrivate::ExternParameterEntity::ExternParameterEntity(con
//      st QString &p, const QString &s)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::ExternParameterEntity *ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityC1ERK7QStringS3_(
    const QString *p,
    const QString *s) {
  return new QXmlSimpleReaderPrivate::ExternParameterEntity(*p, *s);
}

//  reads the data member QString
//      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate21ExternParameterEntity8publicId(
    QXmlSimpleReaderPrivate::ExternParameterEntity *self) {
  return new QString(self->publicId);
}

//  writes the data member QString
//      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate21ExternParameterEntity8publicId(
    QXmlSimpleReaderPrivate::ExternParameterEntity *self,
    const QString *value) {
  self->publicId = *value;
}

//  reads the data member QString
//      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate21ExternParameterEntity8systemId(
    QXmlSimpleReaderPrivate::ExternParameterEntity *self) {
  return new QString(self->systemId);
}

//  writes the data member QString
//      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate21ExternParameterEntity8systemId(
    QXmlSimpleReaderPrivate::ExternParameterEntity *self,
    const QString *value) {
  self->systemId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlSimpleReaderPrivate::ExternParameterEntity::~ExternParameterEntity()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityD1Ev(
    QXmlSimpleReaderPrivate::ExternParameterEntity *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlSimpleReaderPrivate::ExternParameterEntity, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReaderPrivate_ExternParameterEntity() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReaderPrivate::ExternParameterEntity>());
}
