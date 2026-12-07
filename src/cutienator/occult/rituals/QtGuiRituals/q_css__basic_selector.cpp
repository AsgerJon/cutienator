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

//  QCss::BasicSelector::BasicSelector()
extern "C" Q_DECL_EXPORT
QCss::BasicSelector *ritual_ZN4QCss13BasicSelectorC1Ev() {
  return new QCss::BasicSelector();
}

//  QCss::BasicSelector::~BasicSelector()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss13BasicSelectorD1Ev(QCss::BasicSelector *self) {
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

//  QCss::BasicSelector::BasicSelector(const QCss::BasicSelector &other)
extern "C" Q_DECL_EXPORT
QCss::BasicSelector *ritual_ZN4QCss13BasicSelectorC1ERKS0_(
    const QCss::BasicSelector *other) {
  return new QCss::BasicSelector(*other);
}

//  reads the data member QString QCss::BasicSelector::elementName
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss13BasicSelector11elementName(
    QCss::BasicSelector *self) {
  return new QString(self->elementName);
}

//  writes the data member QString QCss::BasicSelector::elementName
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13BasicSelector11elementName(
    QCss::BasicSelector *self,
    const QString *value) {
  self->elementName = *value;
}

//  reads the data member QStringList QCss::BasicSelector::ids
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_4QCss13BasicSelector3ids(
    QCss::BasicSelector *self) {
  return &self->ids;
}

//  writes the data member QStringList QCss::BasicSelector::ids
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13BasicSelector3ids(
    QCss::BasicSelector *self,
    const QList<QString> *value) {
  self->ids = *value;
}

//  reads the data member QList<Pseudo> QCss::BasicSelector::pseudos
extern "C" Q_DECL_EXPORT
QList<QCss::Pseudo> *ritual_get_4QCss13BasicSelector7pseudos(
    QCss::BasicSelector *self) {
  return &self->pseudos;
}

//  writes the data member QList<Pseudo> QCss::BasicSelector::pseudos
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13BasicSelector7pseudos(
    QCss::BasicSelector *self,
    const QList<QCss::Pseudo> *value) {
  self->pseudos = *value;
}

//  reads the data member QList<AttributeSelector>
//      QCss::BasicSelector::attributeSelectors
extern "C" Q_DECL_EXPORT
QList<QCss::AttributeSelector> *ritual_get_4QCss13BasicSelector18attributeSelectors(
    QCss::BasicSelector *self) {
  return &self->attributeSelectors;
}

//  writes the data member QList<AttributeSelector>
//      QCss::BasicSelector::attributeSelectors
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13BasicSelector18attributeSelectors(
    QCss::BasicSelector *self,
    const QList<QCss::AttributeSelector> *value) {
  self->attributeSelectors = *value;
}

//  reads the data member Relation QCss::BasicSelector::relationToNext
extern "C" Q_DECL_EXPORT
QCss::BasicSelector::Relation ritual_get_4QCss13BasicSelector14relationToNext(
    QCss::BasicSelector *self) {
  return self->relationToNext;
}

//  writes the data member Relation QCss::BasicSelector::relationToNext
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13BasicSelector14relationToNext(
    QCss::BasicSelector *self,
    QCss::BasicSelector::Relation value) {
  self->relationToNext = value;
}

//  QList<QCss::BasicSelector>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::BasicSelector> *ritual_list_make_QCss__BasicSelector() {
  return new QList<QCss::BasicSelector>();
}

//  void QList<QCss::BasicSelector>::append(const QCss::BasicSelector &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__BasicSelector(
    QList<QCss::BasicSelector> *self,
    const QCss::BasicSelector *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::BasicSelector>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__BasicSelector(
    const QList<QCss::BasicSelector> *self) {
  return self->size();
}

//  const QCss::BasicSelector &QList<QCss::BasicSelector>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCss::BasicSelector *ritual_list_at_QCss__BasicSelector(
    const QList<QCss::BasicSelector> *self,
    long long index) {
  return new QCss::BasicSelector(self->at(index));
}

//  QList<QCss::BasicSelector>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__BasicSelector(QList<QCss::BasicSelector> *self) {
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

//  the QMetaType of QCss::BasicSelector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_BasicSelector() {
  return new QMetaType(QMetaType::fromType<QCss::BasicSelector>());
}

//  the QMetaType of QList<QCss::BasicSelector>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__BasicSelector() {
  return new QMetaType(QMetaType::fromType<QList<QCss::BasicSelector>>());
}

//  the QMetaSequence of QList<QCss::BasicSelector>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__BasicSelector() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::BasicSelector>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
