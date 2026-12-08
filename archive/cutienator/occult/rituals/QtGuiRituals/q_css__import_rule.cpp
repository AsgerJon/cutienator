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

//  QCss::ImportRule::~ImportRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss10ImportRuleD1Ev(QCss::ImportRule *self) {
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

//  QCss::ImportRule::ImportRule()
extern "C" Q_DECL_EXPORT
QCss::ImportRule *ritual_ZN4QCss10ImportRuleC1Ev() {
  return new QCss::ImportRule();
}

//  QCss::ImportRule::ImportRule(const QCss::ImportRule &other)
extern "C" Q_DECL_EXPORT
QCss::ImportRule *ritual_ZN4QCss10ImportRuleC1ERKS0_(
    const QCss::ImportRule *other) {
  return new QCss::ImportRule(*other);
}

//  reads the data member QString QCss::ImportRule::href
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss10ImportRule4href(QCss::ImportRule *self) {
  return new QString(self->href);
}

//  writes the data member QString QCss::ImportRule::href
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10ImportRule4href(
    QCss::ImportRule *self,
    const QString *value) {
  self->href = *value;
}

//  reads the data member QStringList QCss::ImportRule::media
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_4QCss10ImportRule5media(QCss::ImportRule *self) {
  return &self->media;
}

//  writes the data member QStringList QCss::ImportRule::media
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10ImportRule5media(
    QCss::ImportRule *self,
    const QList<QString> *value) {
  self->media = *value;
}

//  QList<QCss::ImportRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::ImportRule> *ritual_list_make_QCss__ImportRule() {
  return new QList<QCss::ImportRule>();
}

//  void QList<QCss::ImportRule>::append(const QCss::ImportRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__ImportRule(
    QList<QCss::ImportRule> *self,
    const QCss::ImportRule *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::ImportRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__ImportRule(
    const QList<QCss::ImportRule> *self) {
  return self->size();
}

//  const QCss::ImportRule &QList<QCss::ImportRule>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::ImportRule *ritual_list_at_QCss__ImportRule(
    const QList<QCss::ImportRule> *self,
    long long index) {
  return new QCss::ImportRule(self->at(index));
}

//  QList<QCss::ImportRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__ImportRule(QList<QCss::ImportRule> *self) {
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

//  the QMetaType of QCss::ImportRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_ImportRule() {
  return new QMetaType(QMetaType::fromType<QCss::ImportRule>());
}

//  the QMetaType of QList<QCss::ImportRule>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__ImportRule() {
  return new QMetaType(QMetaType::fromType<QList<QCss::ImportRule>>());
}

//  the QMetaSequence of QList<QCss::ImportRule>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__ImportRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::ImportRule>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
