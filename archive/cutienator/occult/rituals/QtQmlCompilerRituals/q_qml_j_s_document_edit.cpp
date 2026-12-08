//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  bool operator==(const QQmlJSDocumentEdit &lhs, const QQmlJSDocumentEdit
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK18QQmlJSDocumentEditS1_(
    const QQmlJSDocumentEdit *lhs,
    const QQmlJSDocumentEdit *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QQmlJSDocumentEdit &lhs, const QQmlJSDocumentEdit
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK18QQmlJSDocumentEditS1_(
    const QQmlJSDocumentEdit *lhs,
    const QQmlJSDocumentEdit *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QQmlJSDocumentEdit::~QQmlJSDocumentEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSDocumentEditD1Ev(QQmlJSDocumentEdit *self) {
  delete self;
}

//  QList<QQmlJSDocumentEdit>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSDocumentEdit> *ritual_list_make_QQmlJSDocumentEdit() {
  return new QList<QQmlJSDocumentEdit>();
}

//  void QList<QQmlJSDocumentEdit>::append(const QQmlJSDocumentEdit &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSDocumentEdit(
    QList<QQmlJSDocumentEdit> *self,
    const QQmlJSDocumentEdit *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSDocumentEdit>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSDocumentEdit(
    const QList<QQmlJSDocumentEdit> *self) {
  return self->size();
}

//  const QQmlJSDocumentEdit &QList<QQmlJSDocumentEdit>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSDocumentEdit *ritual_list_at_QQmlJSDocumentEdit(
    const QList<QQmlJSDocumentEdit> *self,
    long long index) {
  return new QQmlJSDocumentEdit(self->at(index));
}

//  QList<QQmlJSDocumentEdit>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSDocumentEdit(QList<QQmlJSDocumentEdit> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#include <QtQml/private/qqmljssourcelocation_p.h>

//  QQmlJSDocumentEdit::QQmlJSDocumentEdit()
extern "C" Q_DECL_EXPORT
QQmlJSDocumentEdit *ritual_ZN18QQmlJSDocumentEditC1Ev() {
  return new QQmlJSDocumentEdit();
}

//  QQmlJSDocumentEdit::QQmlJSDocumentEdit(const QQmlJSDocumentEdit &other)
extern "C" Q_DECL_EXPORT
QQmlJSDocumentEdit *ritual_ZN18QQmlJSDocumentEditC1ERKS_(
    const QQmlJSDocumentEdit *other) {
  return new QQmlJSDocumentEdit(*other);
}

//  reads the data member QString QQmlJSDocumentEdit::m_filename
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSDocumentEdit10m_filename(
    QQmlJSDocumentEdit *self) {
  return new QString(self->m_filename);
}

//  writes the data member QString QQmlJSDocumentEdit::m_filename
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSDocumentEdit10m_filename(
    QQmlJSDocumentEdit *self,
    const QString *value) {
  self->m_filename = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSDocumentEdit::m_location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_18QQmlJSDocumentEdit10m_location(
    QQmlJSDocumentEdit *self) {
  return &self->m_location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSDocumentEdit::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSDocumentEdit10m_location(
    QQmlJSDocumentEdit *self,
    const QQmlJS::SourceLocation *value) {
  self->m_location = *value;
}

//  reads the data member QString QQmlJSDocumentEdit::m_replacement
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSDocumentEdit13m_replacement(
    QQmlJSDocumentEdit *self) {
  return new QString(self->m_replacement);
}

//  writes the data member QString QQmlJSDocumentEdit::m_replacement
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSDocumentEdit13m_replacement(
    QQmlJSDocumentEdit *self,
    const QString *value) {
  self->m_replacement = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSDocumentEdit, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSDocumentEdit() {
  return new QMetaType(QMetaType::fromType<QQmlJSDocumentEdit>());
}

//  the QMetaType of QList<QQmlJSDocumentEdit>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSDocumentEdit() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSDocumentEdit>>());
}

//  the QMetaSequence of QList<QQmlJSDocumentEdit>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSDocumentEdit() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSDocumentEdit>>());
}
