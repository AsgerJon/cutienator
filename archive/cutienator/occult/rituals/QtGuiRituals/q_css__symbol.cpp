//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QCss::Symbol::Symbol()
extern "C" Q_DECL_EXPORT
QCss::Symbol *ritual_ZN4QCss6SymbolC1Ev() {
  return new QCss::Symbol();
}

//  QString QCss::Symbol::lexem() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QCss6Symbol5lexemEv(const QCss::Symbol *self) {
  return new QString(self->lexem());
}

//  QCss::Symbol::~Symbol()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss6SymbolD1Ev(QCss::Symbol *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qlist.h>

//  QCss::Symbol::Symbol(const QCss::Symbol &other)
extern "C" Q_DECL_EXPORT
QCss::Symbol *ritual_ZN4QCss6SymbolC1ERKS0_(const QCss::Symbol *other) {
  return new QCss::Symbol(*other);
}

//  reads the data member TokenType QCss::Symbol::token
extern "C" Q_DECL_EXPORT
QCss::TokenType ritual_get_4QCss6Symbol5token(QCss::Symbol *self) {
  return self->token;
}

//  writes the data member TokenType QCss::Symbol::token
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Symbol5token(
    QCss::Symbol *self,
    QCss::TokenType value) {
  self->token = value;
}

//  reads the data member QString QCss::Symbol::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss6Symbol4text(QCss::Symbol *self) {
  return new QString(self->text);
}

//  writes the data member QString QCss::Symbol::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Symbol4text(QCss::Symbol *self, const QString *value) {
  self->text = *value;
}

//  reads the data member int QCss::Symbol::start
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss6Symbol5start(QCss::Symbol *self) {
  return self->start;
}

//  writes the data member int QCss::Symbol::start
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Symbol5start(QCss::Symbol *self, int value) {
  self->start = value;
}

//  reads the data member int QCss::Symbol::len
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss6Symbol3len(QCss::Symbol *self) {
  return self->len;
}

//  writes the data member int QCss::Symbol::len
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Symbol3len(QCss::Symbol *self, int value) {
  self->len = value;
}

//  QList<QCss::Symbol>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::Symbol> *ritual_list_make_QCss__Symbol() {
  return new QList<QCss::Symbol>();
}

//  void QList<QCss::Symbol>::append(const QCss::Symbol &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__Symbol(
    QList<QCss::Symbol> *self,
    const QCss::Symbol *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::Symbol>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__Symbol(const QList<QCss::Symbol> *self) {
  return self->size();
}

//  const QCss::Symbol &QList<QCss::Symbol>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::Symbol *ritual_list_at_QCss__Symbol(
    const QList<QCss::Symbol> *self,
    long long index) {
  return new QCss::Symbol(self->at(index));
}

//  QList<QCss::Symbol>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__Symbol(QList<QCss::Symbol> *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::Symbol, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Symbol() {
  return new QMetaType(QMetaType::fromType<QCss::Symbol>());
}

//  the QMetaType of QList<QCss::Symbol>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__Symbol() {
  return new QMetaType(QMetaType::fromType<QList<QCss::Symbol>>());
}

//  the QMetaSequence of QList<QCss::Symbol>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__Symbol() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::Symbol>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
