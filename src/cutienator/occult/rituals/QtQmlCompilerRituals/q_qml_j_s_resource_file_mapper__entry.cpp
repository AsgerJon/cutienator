//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsresourcefilemapper_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsresourcefilemapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQmlJSResourceFileMapper::Entry::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQmlJSResourceFileMapper5Entry7isValidEv(
    const QQmlJSResourceFileMapper::Entry *self) {
  return self->isValid();
}

//  QQmlJSResourceFileMapper::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlJSResourceFileMapper5EntryD1Ev(
    QQmlJSResourceFileMapper::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJSResourceFileMapper::Entry::Entry()
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper::Entry *ritual_ZN24QQmlJSResourceFileMapper5EntryC1Ev() {
  return new QQmlJSResourceFileMapper::Entry();
}

//  QQmlJSResourceFileMapper::Entry::Entry(const
//      QQmlJSResourceFileMapper::Entry &other)
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper::Entry *ritual_ZN24QQmlJSResourceFileMapper5EntryC1ERKS0_(
    const QQmlJSResourceFileMapper::Entry *other) {
  return new QQmlJSResourceFileMapper::Entry(*other);
}

//  reads the data member QString
//      QQmlJSResourceFileMapper::Entry::resourcePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlJSResourceFileMapper5Entry12resourcePath(
    QQmlJSResourceFileMapper::Entry *self) {
  return new QString(self->resourcePath);
}

//  writes the data member QString
//      QQmlJSResourceFileMapper::Entry::resourcePath
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJSResourceFileMapper5Entry12resourcePath(
    QQmlJSResourceFileMapper::Entry *self,
    const QString *value) {
  self->resourcePath = *value;
}

//  reads the data member QString QQmlJSResourceFileMapper::Entry::filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlJSResourceFileMapper5Entry8filePath(
    QQmlJSResourceFileMapper::Entry *self) {
  return new QString(self->filePath);
}

//  writes the data member QString QQmlJSResourceFileMapper::Entry::filePath
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJSResourceFileMapper5Entry8filePath(
    QQmlJSResourceFileMapper::Entry *self,
    const QString *value) {
  self->filePath = *value;
}

//  QList<QQmlJSResourceFileMapper::Entry>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSResourceFileMapper::Entry> *ritual_list_make_QQmlJSResourceFileMapper__Entry() {
  return new QList<QQmlJSResourceFileMapper::Entry>();
}

//  void QList<QQmlJSResourceFileMapper::Entry>::append(const
//      QQmlJSResourceFileMapper::Entry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSResourceFileMapper__Entry(
    QList<QQmlJSResourceFileMapper::Entry> *self,
    const QQmlJSResourceFileMapper::Entry *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSResourceFileMapper::Entry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSResourceFileMapper__Entry(
    const QList<QQmlJSResourceFileMapper::Entry> *self) {
  return self->size();
}

//  const QQmlJSResourceFileMapper::Entry
//      &QList<QQmlJSResourceFileMapper::Entry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper::Entry *ritual_list_at_QQmlJSResourceFileMapper__Entry(
    const QList<QQmlJSResourceFileMapper::Entry> *self,
    long long index) {
  return new QQmlJSResourceFileMapper::Entry(self->at(index));
}

//  QList<QQmlJSResourceFileMapper::Entry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSResourceFileMapper__Entry(
    QList<QQmlJSResourceFileMapper::Entry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSResourceFileMapper::Entry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSResourceFileMapper_Entry() {
  return new QMetaType(QMetaType::fromType<QQmlJSResourceFileMapper::Entry>());
}

//  the QMetaType of QList<QQmlJSResourceFileMapper::Entry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSResourceFileMapper__Entry() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSResourceFileMapper::Entry>>());
}

//  the QMetaSequence of QList<QQmlJSResourceFileMapper::Entry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSResourceFileMapper__Entry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSResourceFileMapper::Entry>>());
}
