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

//  QCss::AttributeSelector::~AttributeSelector()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss17AttributeSelectorD1Ev(QCss::AttributeSelector *self) {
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

//  QCss::AttributeSelector::AttributeSelector()
extern "C" Q_DECL_EXPORT
QCss::AttributeSelector *ritual_ZN4QCss17AttributeSelectorC1Ev() {
  return new QCss::AttributeSelector();
}

//  QCss::AttributeSelector::AttributeSelector(const QCss::AttributeSelector
//      &other)
extern "C" Q_DECL_EXPORT
QCss::AttributeSelector *ritual_ZN4QCss17AttributeSelectorC1ERKS0_(
    const QCss::AttributeSelector *other) {
  return new QCss::AttributeSelector(*other);
}

//  reads the data member QString QCss::AttributeSelector::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss17AttributeSelector4name(
    QCss::AttributeSelector *self) {
  return new QString(self->name);
}

//  writes the data member QString QCss::AttributeSelector::name
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss17AttributeSelector4name(
    QCss::AttributeSelector *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QCss::AttributeSelector::value
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss17AttributeSelector5value(
    QCss::AttributeSelector *self) {
  return new QString(self->value);
}

//  writes the data member QString QCss::AttributeSelector::value
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss17AttributeSelector5value(
    QCss::AttributeSelector *self,
    const QString *value) {
  self->value = *value;
}

//  reads the data member ValueMatchType
//      QCss::AttributeSelector::valueMatchCriterium
extern "C" Q_DECL_EXPORT
QCss::AttributeSelector::ValueMatchType ritual_get_4QCss17AttributeSelector19valueMatchCriterium(
    QCss::AttributeSelector *self) {
  return self->valueMatchCriterium;
}

//  writes the data member ValueMatchType
//      QCss::AttributeSelector::valueMatchCriterium
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss17AttributeSelector19valueMatchCriterium(
    QCss::AttributeSelector *self,
    QCss::AttributeSelector::ValueMatchType value) {
  self->valueMatchCriterium = value;
}

//  QList<QCss::AttributeSelector>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::AttributeSelector> *ritual_list_make_QCss__AttributeSelector() {
  return new QList<QCss::AttributeSelector>();
}

//  void QList<QCss::AttributeSelector>::append(const QCss::AttributeSelector
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__AttributeSelector(
    QList<QCss::AttributeSelector> *self,
    const QCss::AttributeSelector *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::AttributeSelector>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__AttributeSelector(
    const QList<QCss::AttributeSelector> *self) {
  return self->size();
}

//  const QCss::AttributeSelector
//      &QList<QCss::AttributeSelector>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::AttributeSelector *ritual_list_at_QCss__AttributeSelector(
    const QList<QCss::AttributeSelector> *self,
    long long index) {
  return new QCss::AttributeSelector(self->at(index));
}

//  QList<QCss::AttributeSelector>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__AttributeSelector(
    QList<QCss::AttributeSelector> *self) {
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

//  the QMetaType of QCss::AttributeSelector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_AttributeSelector() {
  return new QMetaType(QMetaType::fromType<QCss::AttributeSelector>());
}

//  the QMetaType of QList<QCss::AttributeSelector>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__AttributeSelector() {
  return new QMetaType(QMetaType::fromType<QList<QCss::AttributeSelector>>());
}

//  the QMetaSequence of QList<QCss::AttributeSelector>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__AttributeSelector() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::AttributeSelector>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
