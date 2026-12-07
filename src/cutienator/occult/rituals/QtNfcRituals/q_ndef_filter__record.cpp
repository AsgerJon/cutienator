//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/qndeffilter.h, Qt 6.12.0. Changes made here are lost.
#include <QtNfc/qndeffilter.h>

//  QNdefFilter::Record::~Record()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QNdefFilter6RecordD1Ev(QNdefFilter::Record *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QNdefFilter::Record::Record()
extern "C" Q_DECL_EXPORT
QNdefFilter::Record *ritual_ZN11QNdefFilter6RecordC1Ev() {
  return new QNdefFilter::Record();
}

//  QNdefFilter::Record::Record(const QNdefFilter::Record &other)
extern "C" Q_DECL_EXPORT
QNdefFilter::Record *ritual_ZN11QNdefFilter6RecordC1ERKS0_(
    const QNdefFilter::Record *other) {
  return new QNdefFilter::Record(*other);
}

//  reads the data member QNdefRecord::TypeNameFormat
//      QNdefFilter::Record::typeNameFormat
extern "C" Q_DECL_EXPORT
QNdefRecord::TypeNameFormat ritual_get_11QNdefFilter6Record14typeNameFormat(
    QNdefFilter::Record *self) {
  return self->typeNameFormat;
}

//  writes the data member QNdefRecord::TypeNameFormat
//      QNdefFilter::Record::typeNameFormat
extern "C" Q_DECL_EXPORT
void ritual_set_11QNdefFilter6Record14typeNameFormat(
    QNdefFilter::Record *self,
    QNdefRecord::TypeNameFormat value) {
  self->typeNameFormat = value;
}

//  reads the data member QByteArray QNdefFilter::Record::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QNdefFilter6Record4type(QNdefFilter::Record *self) {
  return &self->type;
}

//  writes the data member QByteArray QNdefFilter::Record::type
extern "C" Q_DECL_EXPORT
void ritual_set_11QNdefFilter6Record4type(
    QNdefFilter::Record *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member unsigned int QNdefFilter::Record::minimum
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_11QNdefFilter6Record7minimum(
    QNdefFilter::Record *self) {
  return self->minimum;
}

//  writes the data member unsigned int QNdefFilter::Record::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_11QNdefFilter6Record7minimum(
    QNdefFilter::Record *self,
    unsigned int value) {
  self->minimum = value;
}

//  reads the data member unsigned int QNdefFilter::Record::maximum
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_11QNdefFilter6Record7maximum(
    QNdefFilter::Record *self) {
  return self->maximum;
}

//  writes the data member unsigned int QNdefFilter::Record::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_11QNdefFilter6Record7maximum(
    QNdefFilter::Record *self,
    unsigned int value) {
  self->maximum = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNdefFilter::Record, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNdefFilter_Record() {
  return new QMetaType(QMetaType::fromType<QNdefFilter::Record>());
}
