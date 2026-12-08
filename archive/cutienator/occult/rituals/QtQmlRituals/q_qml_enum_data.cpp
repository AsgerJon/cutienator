//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlenumdata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlenumdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlEnumData::~QQmlEnumData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlEnumDataD1Ev(QQmlEnumData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qqmlenumvalue_p.h>
#include <QtCore/qlist.h>

//  QQmlEnumData::QQmlEnumData()
extern "C" Q_DECL_EXPORT
QQmlEnumData *ritual_ZN12QQmlEnumDataC1Ev() {
  return new QQmlEnumData();
}

//  QQmlEnumData::QQmlEnumData(const QQmlEnumData &other)
extern "C" Q_DECL_EXPORT
QQmlEnumData *ritual_ZN12QQmlEnumDataC1ERKS_(const QQmlEnumData *other) {
  return new QQmlEnumData(*other);
}

//  reads the data member QString QQmlEnumData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlEnumData4name(QQmlEnumData *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlEnumData::name
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlEnumData4name(
    QQmlEnumData *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QList<QQmlEnumValue> QQmlEnumData::values
extern "C" Q_DECL_EXPORT
QList<QQmlEnumValue> *ritual_get_12QQmlEnumData6values(QQmlEnumData *self) {
  return &self->values;
}

//  writes the data member QList<QQmlEnumValue> QQmlEnumData::values
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlEnumData6values(
    QQmlEnumData *self,
    const QList<QQmlEnumValue> *value) {
  self->values = *value;
}

//  QList<QQmlEnumData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlEnumData> *ritual_list_make_QQmlEnumData() {
  return new QList<QQmlEnumData>();
}

//  void QList<QQmlEnumData>::append(const QQmlEnumData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlEnumData(
    QList<QQmlEnumData> *self,
    const QQmlEnumData *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlEnumData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlEnumData(const QList<QQmlEnumData> *self) {
  return self->size();
}

//  const QQmlEnumData &QList<QQmlEnumData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlEnumData *ritual_list_at_QQmlEnumData(
    const QList<QQmlEnumData> *self,
    long long index) {
  return new QQmlEnumData(self->at(index));
}

//  QList<QQmlEnumData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlEnumData(QList<QQmlEnumData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlEnumData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlEnumData() {
  return new QMetaType(QMetaType::fromType<QQmlEnumData>());
}

//  the QMetaType of QList<QQmlEnumData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlEnumData() {
  return new QMetaType(QMetaType::fromType<QList<QQmlEnumData>>());
}

//  the QMetaSequence of QList<QQmlEnumData>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlEnumData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlEnumData>>());
}
