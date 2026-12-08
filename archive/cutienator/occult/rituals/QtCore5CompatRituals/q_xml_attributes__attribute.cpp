//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore5Compat/qxml.h>
#include <QtCore/qstring.h>

//  QXmlAttributes::Attribute::Attribute()
extern "C" Q_DECL_EXPORT
QXmlAttributes::Attribute *ritual_ZN14QXmlAttributes9AttributeC1Ev() {
  return new QXmlAttributes::Attribute();
}

//  reads the data member QString QXmlAttributes::Attribute::qname
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QXmlAttributes9Attribute5qname(
    QXmlAttributes::Attribute *self) {
  return new QString(self->qname);
}

//  writes the data member QString QXmlAttributes::Attribute::qname
extern "C" Q_DECL_EXPORT
void ritual_set_14QXmlAttributes9Attribute5qname(
    QXmlAttributes::Attribute *self,
    const QString *value) {
  self->qname = *value;
}

//  reads the data member QString QXmlAttributes::Attribute::uri
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QXmlAttributes9Attribute3uri(
    QXmlAttributes::Attribute *self) {
  return new QString(self->uri);
}

//  writes the data member QString QXmlAttributes::Attribute::uri
extern "C" Q_DECL_EXPORT
void ritual_set_14QXmlAttributes9Attribute3uri(
    QXmlAttributes::Attribute *self,
    const QString *value) {
  self->uri = *value;
}

//  reads the data member QString QXmlAttributes::Attribute::localname
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QXmlAttributes9Attribute9localname(
    QXmlAttributes::Attribute *self) {
  return new QString(self->localname);
}

//  writes the data member QString QXmlAttributes::Attribute::localname
extern "C" Q_DECL_EXPORT
void ritual_set_14QXmlAttributes9Attribute9localname(
    QXmlAttributes::Attribute *self,
    const QString *value) {
  self->localname = *value;
}

//  reads the data member QString QXmlAttributes::Attribute::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QXmlAttributes9Attribute5value(
    QXmlAttributes::Attribute *self) {
  return new QString(self->value);
}

//  writes the data member QString QXmlAttributes::Attribute::value
extern "C" Q_DECL_EXPORT
void ritual_set_14QXmlAttributes9Attribute5value(
    QXmlAttributes::Attribute *self,
    const QString *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QXmlAttributes::Attribute::~Attribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXmlAttributes9AttributeD1Ev(
    QXmlAttributes::Attribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlAttributes::Attribute, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlAttributes_Attribute() {
  return new QMetaType(QMetaType::fromType<QXmlAttributes::Attribute>());
}
