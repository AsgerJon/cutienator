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

//  QCss::StyleRule::StyleRule()
extern "C" Q_DECL_EXPORT
QCss::StyleRule *ritual_ZN4QCss9StyleRuleC1Ev() {
  return new QCss::StyleRule();
}

//  QCss::StyleRule::~StyleRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss9StyleRuleD1Ev(QCss::StyleRule *self) {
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

//  QCss::StyleRule::StyleRule(const QCss::StyleRule &other)
extern "C" Q_DECL_EXPORT
QCss::StyleRule *ritual_ZN4QCss9StyleRuleC1ERKS0_(
    const QCss::StyleRule *other) {
  return new QCss::StyleRule(*other);
}

//  reads the data member QList<Selector> QCss::StyleRule::selectors
extern "C" Q_DECL_EXPORT
QList<QCss::Selector> *ritual_get_4QCss9StyleRule9selectors(
    QCss::StyleRule *self) {
  return &self->selectors;
}

//  writes the data member QList<Selector> QCss::StyleRule::selectors
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9StyleRule9selectors(
    QCss::StyleRule *self,
    const QList<QCss::Selector> *value) {
  self->selectors = *value;
}

//  reads the data member QList<Declaration> QCss::StyleRule::declarations
extern "C" Q_DECL_EXPORT
QList<QCss::Declaration> *ritual_get_4QCss9StyleRule12declarations(
    QCss::StyleRule *self) {
  return &self->declarations;
}

//  writes the data member QList<Declaration> QCss::StyleRule::declarations
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9StyleRule12declarations(
    QCss::StyleRule *self,
    const QList<QCss::Declaration> *value) {
  self->declarations = *value;
}

//  reads the data member int QCss::StyleRule::order
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss9StyleRule5order(QCss::StyleRule *self) {
  return self->order;
}

//  writes the data member int QCss::StyleRule::order
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9StyleRule5order(QCss::StyleRule *self, int value) {
  self->order = value;
}

//  QList<QCss::StyleRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::StyleRule> *ritual_list_make_QCss__StyleRule() {
  return new QList<QCss::StyleRule>();
}

//  void QList<QCss::StyleRule>::append(const QCss::StyleRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__StyleRule(
    QList<QCss::StyleRule> *self,
    const QCss::StyleRule *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::StyleRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__StyleRule(
    const QList<QCss::StyleRule> *self) {
  return self->size();
}

//  const QCss::StyleRule &QList<QCss::StyleRule>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::StyleRule *ritual_list_at_QCss__StyleRule(
    const QList<QCss::StyleRule> *self,
    long long index) {
  return new QCss::StyleRule(self->at(index));
}

//  QList<QCss::StyleRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__StyleRule(QList<QCss::StyleRule> *self) {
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

//  the QMetaType of QCss::StyleRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_StyleRule() {
  return new QMetaType(QMetaType::fromType<QCss::StyleRule>());
}

//  the QMetaType of QList<QCss::StyleRule>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__StyleRule() {
  return new QMetaType(QMetaType::fromType<QList<QCss::StyleRule>>());
}

//  the QMetaSequence of QList<QCss::StyleRule>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__StyleRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::StyleRule>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
