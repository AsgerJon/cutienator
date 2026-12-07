//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypePrivate::QQmlSingletonTypeData::~QQmlSingletonTypeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataD1Ev(
    QQmlTypePrivate::QQmlSingletonTypeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData()
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::QQmlSingletonTypeData *ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataC1Ev() {
  return new QQmlTypePrivate::QQmlSingletonTypeData();
}

//  QQmlTypePrivate::QQmlSingletonTypeData::QQmlSingletonTypeData(const
//      QQmlTypePrivate::QQmlSingletonTypeData &other)
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::QQmlSingletonTypeData *ritual_ZN15QQmlTypePrivate21QQmlSingletonTypeDataC1ERKS0_(
    const QQmlTypePrivate::QQmlSingletonTypeData *other) {
  return new QQmlTypePrivate::QQmlSingletonTypeData(*other);
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlTypePrivate::QQmlSingletonTypeData::extFunc
extern "C" Q_DECL_EXPORT
void *ritual_get_15QQmlTypePrivate21QQmlSingletonTypeData7extFunc(
    QQmlTypePrivate::QQmlSingletonTypeData *self) {
  return reinterpret_cast<void *>(self->extFunc);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlTypePrivate::QQmlSingletonTypeData::extFunc
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate21QQmlSingletonTypeData7extFunc(
    QQmlTypePrivate::QQmlSingletonTypeData *self,
    void *value) {
  self->extFunc = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_15QQmlTypePrivate21QQmlSingletonTypeData13extMetaObject(
    QQmlTypePrivate::QQmlSingletonTypeData *self) {
  return self->extMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlTypePrivate::QQmlSingletonTypeData::extMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTypePrivate21QQmlSingletonTypeData13extMetaObject(
    QQmlTypePrivate::QQmlSingletonTypeData *self,
    const QMetaObject *value) {
  self->extMetaObject = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypePrivate::QQmlSingletonTypeData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypePrivate_QQmlSingletonTypeData() {
  return new QMetaType(QMetaType::fromType<QQmlTypePrivate::QQmlSingletonTypeData>());
}
