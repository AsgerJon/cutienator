//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltranslation_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltranslation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QQmlTranslation::QsTrIdData::QsTrIdData(const QString &id, int number)
extern "C" Q_DECL_EXPORT
QQmlTranslation::QsTrIdData *ritual_ZN15QQmlTranslation10QsTrIdDataC1ERK7QStringi(
    const QString *id,
    int number) {
  return new QQmlTranslation::QsTrIdData(*id, number);
}

//  QString QQmlTranslation::QsTrIdData::translate() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlTranslation10QsTrIdData9translateEv(
    const QQmlTranslation::QsTrIdData *self) {
  return new QString(self->translate());
}

//  QByteArray QQmlTranslation::QsTrIdData::id() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QQmlTranslation10QsTrIdData2idEv(
    const QQmlTranslation::QsTrIdData *self) {
  return new QByteArray(self->id());
}

//  int QQmlTranslation::QsTrIdData::number() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlTranslation10QsTrIdData6numberEv(
    const QQmlTranslation::QsTrIdData *self) {
  return self->number();
}

//  QQmlTranslation::QsTrIdData::~QsTrIdData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTranslation10QsTrIdDataD1Ev(
    QQmlTranslation::QsTrIdData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTranslation::QsTrIdData::QsTrIdData(const QQmlTranslation::QsTrIdData
//      &other)
extern "C" Q_DECL_EXPORT
QQmlTranslation::QsTrIdData *ritual_ZN15QQmlTranslation10QsTrIdDataC1ERKS0_(
    const QQmlTranslation::QsTrIdData *other) {
  return new QQmlTranslation::QsTrIdData(*other);
}

//  reads the data member QByteArray QQmlTranslation::QsTrIdData::m_id
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QQmlTranslation10QsTrIdData4m_id(
    QQmlTranslation::QsTrIdData *self) {
  return &self->m_id;
}

//  writes the data member QByteArray QQmlTranslation::QsTrIdData::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation10QsTrIdData4m_id(
    QQmlTranslation::QsTrIdData *self,
    const QByteArray *value) {
  self->m_id = *value;
}

//  reads the data member int QQmlTranslation::QsTrIdData::m_number
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTranslation10QsTrIdData8m_number(
    QQmlTranslation::QsTrIdData *self) {
  return self->m_number;
}

//  writes the data member int QQmlTranslation::QsTrIdData::m_number
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation10QsTrIdData8m_number(
    QQmlTranslation::QsTrIdData *self,
    int value) {
  self->m_number = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTranslation::QsTrIdData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTranslation_QsTrIdData() {
  return new QMetaType(QMetaType::fromType<QQmlTranslation::QsTrIdData>());
}
