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

//  QQmlTranslation::QsTrData::QsTrData(const QString &fileNameForContext,
//      const QString &text, const QString &comment, int number)
extern "C" Q_DECL_EXPORT
QQmlTranslation::QsTrData *ritual_ZN15QQmlTranslation8QsTrDataC1ERK7QStringS3_S3_i(
    const QString *fileNameForContext,
    const QString *text,
    const QString *comment,
    int number) {
  return new QQmlTranslation::QsTrData(
      *fileNameForContext,
      *text,
      *comment,
      number);
}

//  QString QQmlTranslation::QsTrData::translate() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlTranslation8QsTrData9translateEv(
    const QQmlTranslation::QsTrData *self) {
  return new QString(self->translate());
}

//  QByteArray QQmlTranslation::QsTrData::context() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QQmlTranslation8QsTrData7contextEv(
    const QQmlTranslation::QsTrData *self) {
  return new QByteArray(self->context());
}

//  QByteArray QQmlTranslation::QsTrData::text() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QQmlTranslation8QsTrData4textEv(
    const QQmlTranslation::QsTrData *self) {
  return new QByteArray(self->text());
}

//  QByteArray QQmlTranslation::QsTrData::comment() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK15QQmlTranslation8QsTrData7commentEv(
    const QQmlTranslation::QsTrData *self) {
  return new QByteArray(self->comment());
}

//  int QQmlTranslation::QsTrData::number() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlTranslation8QsTrData6numberEv(
    const QQmlTranslation::QsTrData *self) {
  return self->number();
}

//  QQmlTranslation::QsTrData::~QsTrData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTranslation8QsTrDataD1Ev(
    QQmlTranslation::QsTrData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTranslation::QsTrData::QsTrData(const QQmlTranslation::QsTrData
//      &other)
extern "C" Q_DECL_EXPORT
QQmlTranslation::QsTrData *ritual_ZN15QQmlTranslation8QsTrDataC1ERKS0_(
    const QQmlTranslation::QsTrData *other) {
  return new QQmlTranslation::QsTrData(*other);
}

//  reads the data member QByteArray QQmlTranslation::QsTrData::m_context
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QQmlTranslation8QsTrData9m_context(
    QQmlTranslation::QsTrData *self) {
  return &self->m_context;
}

//  writes the data member QByteArray QQmlTranslation::QsTrData::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation8QsTrData9m_context(
    QQmlTranslation::QsTrData *self,
    const QByteArray *value) {
  self->m_context = *value;
}

//  reads the data member QByteArray QQmlTranslation::QsTrData::m_text
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QQmlTranslation8QsTrData6m_text(
    QQmlTranslation::QsTrData *self) {
  return &self->m_text;
}

//  writes the data member QByteArray QQmlTranslation::QsTrData::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation8QsTrData6m_text(
    QQmlTranslation::QsTrData *self,
    const QByteArray *value) {
  self->m_text = *value;
}

//  reads the data member QByteArray QQmlTranslation::QsTrData::m_comment
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_15QQmlTranslation8QsTrData9m_comment(
    QQmlTranslation::QsTrData *self) {
  return &self->m_comment;
}

//  writes the data member QByteArray QQmlTranslation::QsTrData::m_comment
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation8QsTrData9m_comment(
    QQmlTranslation::QsTrData *self,
    const QByteArray *value) {
  self->m_comment = *value;
}

//  reads the data member int QQmlTranslation::QsTrData::m_number
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlTranslation8QsTrData8m_number(
    QQmlTranslation::QsTrData *self) {
  return self->m_number;
}

//  writes the data member int QQmlTranslation::QsTrData::m_number
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlTranslation8QsTrData8m_number(
    QQmlTranslation::QsTrData *self,
    int value) {
  self->m_number = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTranslation::QsTrData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTranslation_QsTrData() {
  return new QMetaType(QMetaType::fromType<QQmlTranslation::QsTrData>());
}
