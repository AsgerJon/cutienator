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

//  QCss::AnimationRule::~AnimationRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss13AnimationRuleD1Ev(QCss::AnimationRule *self) {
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

//  QCss::AnimationRule::AnimationRule()
extern "C" Q_DECL_EXPORT
QCss::AnimationRule *ritual_ZN4QCss13AnimationRuleC1Ev() {
  return new QCss::AnimationRule();
}

//  QCss::AnimationRule::AnimationRule(const QCss::AnimationRule &other)
extern "C" Q_DECL_EXPORT
QCss::AnimationRule *ritual_ZN4QCss13AnimationRuleC1ERKS0_(
    const QCss::AnimationRule *other) {
  return new QCss::AnimationRule(*other);
}

//  reads the data member QString QCss::AnimationRule::animName
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss13AnimationRule8animName(
    QCss::AnimationRule *self) {
  return new QString(self->animName);
}

//  writes the data member QString QCss::AnimationRule::animName
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13AnimationRule8animName(
    QCss::AnimationRule *self,
    const QString *value) {
  self->animName = *value;
}

//  reads the data member QList<AnimationRuleSet>
//      QCss::AnimationRule::ruleSets
extern "C" Q_DECL_EXPORT
QList<QCss::AnimationRule::AnimationRuleSet> *ritual_get_4QCss13AnimationRule8ruleSets(
    QCss::AnimationRule *self) {
  return &self->ruleSets;
}

//  writes the data member QList<AnimationRuleSet>
//      QCss::AnimationRule::ruleSets
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13AnimationRule8ruleSets(
    QCss::AnimationRule *self,
    const QList<QCss::AnimationRule::AnimationRuleSet> *value) {
  self->ruleSets = *value;
}

//  QList<QCss::AnimationRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::AnimationRule> *ritual_list_make_QCss__AnimationRule() {
  return new QList<QCss::AnimationRule>();
}

//  void QList<QCss::AnimationRule>::append(const QCss::AnimationRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__AnimationRule(
    QList<QCss::AnimationRule> *self,
    const QCss::AnimationRule *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::AnimationRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__AnimationRule(
    const QList<QCss::AnimationRule> *self) {
  return self->size();
}

//  const QCss::AnimationRule &QList<QCss::AnimationRule>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCss::AnimationRule *ritual_list_at_QCss__AnimationRule(
    const QList<QCss::AnimationRule> *self,
    long long index) {
  return new QCss::AnimationRule(self->at(index));
}

//  QList<QCss::AnimationRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__AnimationRule(QList<QCss::AnimationRule> *self) {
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

//  the QMetaType of QCss::AnimationRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_AnimationRule() {
  return new QMetaType(QMetaType::fromType<QCss::AnimationRule>());
}

//  the QMetaType of QList<QCss::AnimationRule>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__AnimationRule() {
  return new QMetaType(QMetaType::fromType<QList<QCss::AnimationRule>>());
}

//  the QMetaSequence of QList<QCss::AnimationRule>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__AnimationRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::AnimationRule>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
