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

//  QCss::PageRule::~PageRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss8PageRuleD1Ev(QCss::PageRule *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QCss::PageRule::PageRule()
extern "C" Q_DECL_EXPORT
QCss::PageRule *ritual_ZN4QCss8PageRuleC1Ev() {
  return new QCss::PageRule();
}

//  QCss::PageRule::PageRule(const QCss::PageRule &other)
extern "C" Q_DECL_EXPORT
QCss::PageRule *ritual_ZN4QCss8PageRuleC1ERKS0_(
    const QCss::PageRule *other) {
  return new QCss::PageRule(*other);
}

//  reads the data member QString QCss::PageRule::selector
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss8PageRule8selector(QCss::PageRule *self) {
  return new QString(self->selector);
}

//  writes the data member QString QCss::PageRule::selector
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss8PageRule8selector(
    QCss::PageRule *self,
    const QString *value) {
  self->selector = *value;
}

//  reads the data member QList<Declaration> QCss::PageRule::declarations
extern "C" Q_DECL_EXPORT
QList<QCss::Declaration> *ritual_get_4QCss8PageRule12declarations(
    QCss::PageRule *self) {
  return &self->declarations;
}

//  writes the data member QList<Declaration> QCss::PageRule::declarations
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss8PageRule12declarations(
    QCss::PageRule *self,
    const QList<QCss::Declaration> *value) {
  self->declarations = *value;
}

//  QList<QCss::PageRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::PageRule> *ritual_list_make_QCss__PageRule() {
  return new QList<QCss::PageRule>();
}

//  void QList<QCss::PageRule>::append(const QCss::PageRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__PageRule(
    QList<QCss::PageRule> *self,
    const QCss::PageRule *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::PageRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__PageRule(
    const QList<QCss::PageRule> *self) {
  return self->size();
}

//  const QCss::PageRule &QList<QCss::PageRule>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::PageRule *ritual_list_at_QCss__PageRule(
    const QList<QCss::PageRule> *self,
    long long index) {
  return new QCss::PageRule(self->at(index));
}

//  QList<QCss::PageRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__PageRule(QList<QCss::PageRule> *self) {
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

//  the QMetaType of QCss::PageRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_PageRule() {
  return new QMetaType(QMetaType::fromType<QCss::PageRule>());
}

//  the QMetaType of QList<QCss::PageRule>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__PageRule() {
  return new QMetaType(QMetaType::fromType<QList<QCss::PageRule>>());
}

//  the QMetaSequence of QList<QCss::PageRule>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__PageRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::PageRule>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
