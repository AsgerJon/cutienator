//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QFontDatabasePrivate::ApplicationFont::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QFontDatabasePrivate15ApplicationFont6isNullEv(
    const QFontDatabasePrivate::ApplicationFont *self) {
  return self->isNull();
}

//  bool QFontDatabasePrivate::ApplicationFont::isPopulated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QFontDatabasePrivate15ApplicationFont11isPopulatedEv(
    const QFontDatabasePrivate::ApplicationFont *self) {
  return self->isPopulated();
}

//  QFontDatabasePrivate::ApplicationFont::~ApplicationFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate15ApplicationFontD1Ev(
    QFontDatabasePrivate::ApplicationFont *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QFontDatabasePrivate::ApplicationFont::ApplicationFont()
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont *ritual_ZN20QFontDatabasePrivate15ApplicationFontC1Ev() {
  return new QFontDatabasePrivate::ApplicationFont();
}

//  QFontDatabasePrivate::ApplicationFont::ApplicationFont(const
//      QFontDatabasePrivate::ApplicationFont &other)
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont *ritual_ZN20QFontDatabasePrivate15ApplicationFontC1ERKS0_(
    const QFontDatabasePrivate::ApplicationFont *other) {
  return new QFontDatabasePrivate::ApplicationFont(*other);
}

//  reads the data member QString
//      QFontDatabasePrivate::ApplicationFont::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QFontDatabasePrivate15ApplicationFont8fileName(
    QFontDatabasePrivate::ApplicationFont *self) {
  return new QString(self->fileName);
}

//  writes the data member QString
//      QFontDatabasePrivate::ApplicationFont::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont8fileName(
    QFontDatabasePrivate::ApplicationFont *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QByteArray
//      QFontDatabasePrivate::ApplicationFont::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QFontDatabasePrivate15ApplicationFont4data(
    QFontDatabasePrivate::ApplicationFont *self) {
  return &self->data;
}

//  writes the data member QByteArray
//      QFontDatabasePrivate::ApplicationFont::data
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont4data(
    QFontDatabasePrivate::ApplicationFont *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QList<Properties>
//      QFontDatabasePrivate::ApplicationFont::properties
extern "C" Q_DECL_EXPORT
QList<QFontDatabasePrivate::ApplicationFont::Properties> *ritual_get_20QFontDatabasePrivate15ApplicationFont10properties(
    QFontDatabasePrivate::ApplicationFont *self) {
  return &self->properties;
}

//  writes the data member QList<Properties>
//      QFontDatabasePrivate::ApplicationFont::properties
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10properties(
    QFontDatabasePrivate::ApplicationFont *self,
    const QList<QFontDatabasePrivate::ApplicationFont::Properties> *value) {
  self->properties = *value;
}

//  QList<QFontDatabasePrivate::ApplicationFont>::QList()
extern "C" Q_DECL_EXPORT
QList<QFontDatabasePrivate::ApplicationFont> *ritual_list_make_QFontDatabasePrivate__ApplicationFont() {
  return new QList<QFontDatabasePrivate::ApplicationFont>();
}

//  void QList<QFontDatabasePrivate::ApplicationFont>::append(const
//      QFontDatabasePrivate::ApplicationFont &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFontDatabasePrivate__ApplicationFont(
    QList<QFontDatabasePrivate::ApplicationFont> *self,
    const QFontDatabasePrivate::ApplicationFont *element) {
  self->append(*element);
}

//  qsizetype QList<QFontDatabasePrivate::ApplicationFont>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFontDatabasePrivate__ApplicationFont(
    const QList<QFontDatabasePrivate::ApplicationFont> *self) {
  return self->size();
}

//  const QFontDatabasePrivate::ApplicationFont
//      &QList<QFontDatabasePrivate::ApplicationFont>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont *ritual_list_at_QFontDatabasePrivate__ApplicationFont(
    const QList<QFontDatabasePrivate::ApplicationFont> *self,
    long long index) {
  return new QFontDatabasePrivate::ApplicationFont(self->at(index));
}

//  QList<QFontDatabasePrivate::ApplicationFont>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFontDatabasePrivate__ApplicationFont(
    QList<QFontDatabasePrivate::ApplicationFont> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontDatabasePrivate::ApplicationFont, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontDatabasePrivate_ApplicationFont() {
  return new QMetaType(QMetaType::fromType<QFontDatabasePrivate::ApplicationFont>());
}

//  the QMetaType of QList<QFontDatabasePrivate::ApplicationFont>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFontDatabasePrivate__ApplicationFont() {
  return new QMetaType(QMetaType::fromType<QList<QFontDatabasePrivate::ApplicationFont>>());
}

//  the QMetaSequence of QList<QFontDatabasePrivate::ApplicationFont>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFontDatabasePrivate__ApplicationFont() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFontDatabasePrivate::ApplicationFont>>());
}
