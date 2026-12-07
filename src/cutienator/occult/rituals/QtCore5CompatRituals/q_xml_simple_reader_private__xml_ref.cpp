//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qchar.h>

//  QXmlSimpleReaderPrivate::XmlRef::XmlRef()
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::XmlRef *ritual_ZN23QXmlSimpleReaderPrivate6XmlRefC1Ev() {
  return new QXmlSimpleReaderPrivate::XmlRef();
}

//  QXmlSimpleReaderPrivate::XmlRef::XmlRef(const QString &_name, const
//      QString &_value)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::XmlRef *ritual_ZN23QXmlSimpleReaderPrivate6XmlRefC1ERK7QStringS3_(
    const QString *_name,
    const QString *_value) {
  return new QXmlSimpleReaderPrivate::XmlRef(*_name, *_value);
}

//  bool QXmlSimpleReaderPrivate::XmlRef::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QXmlSimpleReaderPrivate6XmlRef7isEmptyEv(
    const QXmlSimpleReaderPrivate::XmlRef *self) {
  return self->isEmpty();
}

//  QChar QXmlSimpleReaderPrivate::XmlRef::next()
extern "C" Q_DECL_EXPORT
QChar *ritual_ZN23QXmlSimpleReaderPrivate6XmlRef4nextEv(
    QXmlSimpleReaderPrivate::XmlRef *self) {
  return new QChar(self->next());
}

//  reads the data member QString QXmlSimpleReaderPrivate::XmlRef::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate6XmlRef4name(
    QXmlSimpleReaderPrivate::XmlRef *self) {
  return new QString(self->name);
}

//  writes the data member QString QXmlSimpleReaderPrivate::XmlRef::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate6XmlRef4name(
    QXmlSimpleReaderPrivate::XmlRef *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::XmlRef::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate6XmlRef5value(
    QXmlSimpleReaderPrivate::XmlRef *self) {
  return new QString(self->value);
}

//  writes the data member QString QXmlSimpleReaderPrivate::XmlRef::value
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate6XmlRef5value(
    QXmlSimpleReaderPrivate::XmlRef *self,
    const QString *value) {
  self->value = *value;
}

//  reads the data member int QXmlSimpleReaderPrivate::XmlRef::index
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate6XmlRef5index(
    QXmlSimpleReaderPrivate::XmlRef *self) {
  return self->index;
}

//  writes the data member int QXmlSimpleReaderPrivate::XmlRef::index
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate6XmlRef5index(
    QXmlSimpleReaderPrivate::XmlRef *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlSimpleReaderPrivate::XmlRef::~XmlRef()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate6XmlRefD1Ev(
    QXmlSimpleReaderPrivate::XmlRef *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlSimpleReaderPrivate::XmlRef, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReaderPrivate_XmlRef() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReaderPrivate::XmlRef>());
}
