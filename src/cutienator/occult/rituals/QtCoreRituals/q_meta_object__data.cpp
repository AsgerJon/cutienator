//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

//  QMetaObject::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaObject::Data *ritual_ZN11QMetaObject4DataC1Ev() {
  return new QMetaObject::Data();
}

//  QMetaObject::Data::Data(const QMetaObject::Data &other)
extern "C" Q_DECL_EXPORT
QMetaObject::Data *ritual_ZN11QMetaObject4DataC1ERKS0_(
    const QMetaObject::Data *other) {
  return new QMetaObject::Data(*other);
}

//  QMetaObject::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject4DataD1Ev(QMetaObject::Data *self) {
  delete self;
}

//  reads the data member SuperData QMetaObject::Data::superdata
extern "C" Q_DECL_EXPORT
QMetaObject::SuperData *ritual_get_11QMetaObject4Data9superdata(
    QMetaObject::Data *self) {
  return &self->superdata;
}

//  writes the data member SuperData QMetaObject::Data::superdata
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data9superdata(
    QMetaObject::Data *self,
    const QMetaObject::SuperData *value) {
  self->superdata = *value;
}

//  reads the data member const uint * QMetaObject::Data::stringdata
extern "C" Q_DECL_EXPORT
const uint *ritual_get_11QMetaObject4Data10stringdata(
    QMetaObject::Data *self) {
  return self->stringdata;
}

//  writes the data member const uint * QMetaObject::Data::stringdata
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data10stringdata(
    QMetaObject::Data *self,
    const uint *value) {
  self->stringdata = value;
}

//  reads the data member const uint * QMetaObject::Data::data
extern "C" Q_DECL_EXPORT
const uint *ritual_get_11QMetaObject4Data4data(QMetaObject::Data *self) {
  return self->data;
}

//  writes the data member const uint * QMetaObject::Data::data
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data4data(
    QMetaObject::Data *self,
    const uint *value) {
  self->data = value;
}

//  reads the data member StaticMetacallFunction
//      QMetaObject::Data::static_metacall
extern "C" Q_DECL_EXPORT
void *ritual_get_11QMetaObject4Data15static_metacall(
    QMetaObject::Data *self) {
  return reinterpret_cast<void *>(self->static_metacall);
}

//  writes the data member StaticMetacallFunction
//      QMetaObject::Data::static_metacall
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data15static_metacall(
    QMetaObject::Data *self,
    void *value) {
  self->static_metacall = reinterpret_cast<QMetaObject::Data::StaticMetacallFunction>(value);
}

//  reads the data member const SuperData *
//      QMetaObject::Data::relatedMetaObjects
extern "C" Q_DECL_EXPORT
const QMetaObject::SuperData *ritual_get_11QMetaObject4Data18relatedMetaObjects(
    QMetaObject::Data *self) {
  return self->relatedMetaObjects;
}

//  writes the data member const SuperData *
//      QMetaObject::Data::relatedMetaObjects
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data18relatedMetaObjects(
    QMetaObject::Data *self,
    const QMetaObject::SuperData *value) {
  self->relatedMetaObjects = value;
}

//  reads the data member void * QMetaObject::Data::extradata
extern "C" Q_DECL_EXPORT
void *ritual_get_11QMetaObject4Data9extradata(QMetaObject::Data *self) {
  return self->extradata;
}

//  writes the data member void * QMetaObject::Data::extradata
extern "C" Q_DECL_EXPORT
void ritual_set_11QMetaObject4Data9extradata(
    QMetaObject::Data *self,
    void *value) {
  self->extradata = value;
}

//  the QMetaType of QMetaObject::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObject_Data() {
  return new QMetaType(QMetaType::fromType<QMetaObject::Data>());
}
