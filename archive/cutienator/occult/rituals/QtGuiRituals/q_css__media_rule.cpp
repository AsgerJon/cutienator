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

//  QCss::MediaRule::~MediaRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss9MediaRuleD1Ev(QCss::MediaRule *self) {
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

//  QCss::MediaRule::MediaRule()
extern "C" Q_DECL_EXPORT
QCss::MediaRule *ritual_ZN4QCss9MediaRuleC1Ev() {
  return new QCss::MediaRule();
}

//  QCss::MediaRule::MediaRule(const QCss::MediaRule &other)
extern "C" Q_DECL_EXPORT
QCss::MediaRule *ritual_ZN4QCss9MediaRuleC1ERKS0_(
    const QCss::MediaRule *other) {
  return new QCss::MediaRule(*other);
}

//  reads the data member QStringList QCss::MediaRule::media
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_4QCss9MediaRule5media(QCss::MediaRule *self) {
  return &self->media;
}

//  writes the data member QStringList QCss::MediaRule::media
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9MediaRule5media(
    QCss::MediaRule *self,
    const QList<QString> *value) {
  self->media = *value;
}

//  reads the data member QList<StyleRule> QCss::MediaRule::styleRules
extern "C" Q_DECL_EXPORT
QList<QCss::StyleRule> *ritual_get_4QCss9MediaRule10styleRules(
    QCss::MediaRule *self) {
  return &self->styleRules;
}

//  writes the data member QList<StyleRule> QCss::MediaRule::styleRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9MediaRule10styleRules(
    QCss::MediaRule *self,
    const QList<QCss::StyleRule> *value) {
  self->styleRules = *value;
}

//  QList<QCss::MediaRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::MediaRule> *ritual_list_make_QCss__MediaRule() {
  return new QList<QCss::MediaRule>();
}

//  void QList<QCss::MediaRule>::append(const QCss::MediaRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__MediaRule(
    QList<QCss::MediaRule> *self,
    const QCss::MediaRule *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::MediaRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__MediaRule(
    const QList<QCss::MediaRule> *self) {
  return self->size();
}

//  const QCss::MediaRule &QList<QCss::MediaRule>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::MediaRule *ritual_list_at_QCss__MediaRule(
    const QList<QCss::MediaRule> *self,
    long long index) {
  return new QCss::MediaRule(self->at(index));
}

//  QList<QCss::MediaRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__MediaRule(QList<QCss::MediaRule> *self) {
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

//  the QMetaType of QCss::MediaRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_MediaRule() {
  return new QMetaType(QMetaType::fromType<QCss::MediaRule>());
}

//  the QMetaType of QList<QCss::MediaRule>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__MediaRule() {
  return new QMetaType(QMetaType::fromType<QList<QCss::MediaRule>>());
}

//  the QMetaSequence of QList<QCss::MediaRule>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__MediaRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::MediaRule>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
