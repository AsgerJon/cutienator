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

//  QCss::AnimationRule::AnimationRuleSet::~AnimationRuleSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss13AnimationRule16AnimationRuleSetD1Ev(
    QCss::AnimationRule::AnimationRuleSet *self) {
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

//  QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet()
extern "C" Q_DECL_EXPORT
QCss::AnimationRule::AnimationRuleSet *ritual_ZN4QCss13AnimationRule16AnimationRuleSetC1Ev() {
  return new QCss::AnimationRule::AnimationRuleSet();
}

//  QCss::AnimationRule::AnimationRuleSet::AnimationRuleSet(const
//      QCss::AnimationRule::AnimationRuleSet &other)
extern "C" Q_DECL_EXPORT
QCss::AnimationRule::AnimationRuleSet *ritual_ZN4QCss13AnimationRule16AnimationRuleSetC1ERKS1_(
    const QCss::AnimationRule::AnimationRuleSet *other) {
  return new QCss::AnimationRule::AnimationRuleSet(*other);
}

//  reads the data member float
//      QCss::AnimationRule::AnimationRuleSet::keyFrame
extern "C" Q_DECL_EXPORT
float ritual_get_4QCss13AnimationRule16AnimationRuleSet8keyFrame(
    QCss::AnimationRule::AnimationRuleSet *self) {
  return self->keyFrame;
}

//  writes the data member float
//      QCss::AnimationRule::AnimationRuleSet::keyFrame
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13AnimationRule16AnimationRuleSet8keyFrame(
    QCss::AnimationRule::AnimationRuleSet *self,
    float value) {
  self->keyFrame = value;
}

//  reads the data member QList<Declaration>
//      QCss::AnimationRule::AnimationRuleSet::declarations
extern "C" Q_DECL_EXPORT
QList<QCss::Declaration> *ritual_get_4QCss13AnimationRule16AnimationRuleSet12declarations(
    QCss::AnimationRule::AnimationRuleSet *self) {
  return &self->declarations;
}

//  writes the data member QList<Declaration>
//      QCss::AnimationRule::AnimationRuleSet::declarations
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13AnimationRule16AnimationRuleSet12declarations(
    QCss::AnimationRule::AnimationRuleSet *self,
    const QList<QCss::Declaration> *value) {
  self->declarations = *value;
}

//  reads the data member Declaration
//      QCss::AnimationRule::AnimationRuleSet::timingFunction
extern "C" Q_DECL_EXPORT
QCss::Declaration *ritual_get_4QCss13AnimationRule16AnimationRuleSet14timingFunction(
    QCss::AnimationRule::AnimationRuleSet *self) {
  return &self->timingFunction;
}

//  writes the data member Declaration
//      QCss::AnimationRule::AnimationRuleSet::timingFunction
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13AnimationRule16AnimationRuleSet14timingFunction(
    QCss::AnimationRule::AnimationRuleSet *self,
    const QCss::Declaration *value) {
  self->timingFunction = *value;
}

//  QList<QCss::AnimationRule::AnimationRuleSet>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::AnimationRule::AnimationRuleSet> *ritual_list_make_QCss__AnimationRule__AnimationRuleSet() {
  return new QList<QCss::AnimationRule::AnimationRuleSet>();
}

//  void QList<QCss::AnimationRule::AnimationRuleSet>::append(const
//      QCss::AnimationRule::AnimationRuleSet &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__AnimationRule__AnimationRuleSet(
    QList<QCss::AnimationRule::AnimationRuleSet> *self,
    const QCss::AnimationRule::AnimationRuleSet *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::AnimationRule::AnimationRuleSet>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__AnimationRule__AnimationRuleSet(
    const QList<QCss::AnimationRule::AnimationRuleSet> *self) {
  return self->size();
}

//  const QCss::AnimationRule::AnimationRuleSet
//      &QList<QCss::AnimationRule::AnimationRuleSet>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::AnimationRule::AnimationRuleSet *ritual_list_at_QCss__AnimationRule__AnimationRuleSet(
    const QList<QCss::AnimationRule::AnimationRuleSet> *self,
    long long index) {
  return new QCss::AnimationRule::AnimationRuleSet(self->at(index));
}

//  QList<QCss::AnimationRule::AnimationRuleSet>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__AnimationRule__AnimationRuleSet(
    QList<QCss::AnimationRule::AnimationRuleSet> *self) {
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

//  the QMetaType of QCss::AnimationRule::AnimationRuleSet, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_AnimationRule_AnimationRuleSet() {
  return new QMetaType(QMetaType::fromType<QCss::AnimationRule::AnimationRuleSet>());
}

//  the QMetaType of QList<QCss::AnimationRule::AnimationRuleSet>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__AnimationRule__AnimationRuleSet() {
  return new QMetaType(QMetaType::fromType<QList<QCss::AnimationRule::AnimationRuleSet>>());
}

//  the QMetaSequence of QList<QCss::AnimationRule::AnimationRuleSet>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__AnimationRule__AnimationRuleSet() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::AnimationRule::AnimationRuleSet>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
