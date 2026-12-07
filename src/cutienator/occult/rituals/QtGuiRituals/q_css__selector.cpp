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

//  int QCss::Selector::specificity() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK4QCss8Selector11specificityEv(const QCss::Selector *self) {
  return self->specificity();
}

//  quint64 QCss::Selector::pseudoClass(quint64 *negated) const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK4QCss8Selector11pseudoClassEPy(
    const QCss::Selector *self,
    quint64 *negated) {
  return self->pseudoClass(negated);
}

//  QString QCss::Selector::pseudoElement() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QCss8Selector13pseudoElementEv(
    const QCss::Selector *self) {
  return new QString(self->pseudoElement());
}

//  QCss::Selector::~Selector()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss8SelectorD1Ev(QCss::Selector *self) {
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

//  QCss::Selector::Selector()
extern "C" Q_DECL_EXPORT
QCss::Selector *ritual_ZN4QCss8SelectorC1Ev() {
  return new QCss::Selector();
}

//  QCss::Selector::Selector(const QCss::Selector &other)
extern "C" Q_DECL_EXPORT
QCss::Selector *ritual_ZN4QCss8SelectorC1ERKS0_(
    const QCss::Selector *other) {
  return new QCss::Selector(*other);
}

//  reads the data member QList<BasicSelector> QCss::Selector::basicSelectors
extern "C" Q_DECL_EXPORT
QList<QCss::BasicSelector> *ritual_get_4QCss8Selector14basicSelectors(
    QCss::Selector *self) {
  return &self->basicSelectors;
}

//  writes the data member QList<BasicSelector>
//      QCss::Selector::basicSelectors
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss8Selector14basicSelectors(
    QCss::Selector *self,
    const QList<QCss::BasicSelector> *value) {
  self->basicSelectors = *value;
}

//  QList<QCss::Selector>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::Selector> *ritual_list_make_QCss__Selector() {
  return new QList<QCss::Selector>();
}

//  void QList<QCss::Selector>::append(const QCss::Selector &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__Selector(
    QList<QCss::Selector> *self,
    const QCss::Selector *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::Selector>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__Selector(
    const QList<QCss::Selector> *self) {
  return self->size();
}

//  const QCss::Selector &QList<QCss::Selector>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::Selector *ritual_list_at_QCss__Selector(
    const QList<QCss::Selector> *self,
    long long index) {
  return new QCss::Selector(self->at(index));
}

//  QList<QCss::Selector>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__Selector(QList<QCss::Selector> *self) {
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

//  the QMetaType of QCss::Selector, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Selector() {
  return new QMetaType(QMetaType::fromType<QCss::Selector>());
}

//  the QMetaType of QList<QCss::Selector>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__Selector() {
  return new QMetaType(QMetaType::fromType<QList<QCss::Selector>>());
}

//  the QMetaSequence of QList<QCss::Selector>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__Selector() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::Selector>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
