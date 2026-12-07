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

//  QCss::Pseudo::Pseudo()
extern "C" Q_DECL_EXPORT
QCss::Pseudo *ritual_ZN4QCss6PseudoC1Ev() {
  return new QCss::Pseudo();
}

//  QCss::Pseudo::~Pseudo()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss6PseudoD1Ev(QCss::Pseudo *self) {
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

//  QCss::Pseudo::Pseudo(const QCss::Pseudo &other)
extern "C" Q_DECL_EXPORT
QCss::Pseudo *ritual_ZN4QCss6PseudoC1ERKS0_(const QCss::Pseudo *other) {
  return new QCss::Pseudo(*other);
}

//  reads the data member quint64 QCss::Pseudo::type
extern "C" Q_DECL_EXPORT
quint64 ritual_get_4QCss6Pseudo4type(QCss::Pseudo *self) {
  return self->type;
}

//  writes the data member quint64 QCss::Pseudo::type
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Pseudo4type(QCss::Pseudo *self, quint64 value) {
  self->type = value;
}

//  reads the data member QString QCss::Pseudo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss6Pseudo4name(QCss::Pseudo *self) {
  return new QString(self->name);
}

//  writes the data member QString QCss::Pseudo::name
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Pseudo4name(QCss::Pseudo *self, const QString *value) {
  self->name = *value;
}

//  reads the data member QString QCss::Pseudo::function
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss6Pseudo8function(QCss::Pseudo *self) {
  return new QString(self->function);
}

//  writes the data member QString QCss::Pseudo::function
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Pseudo8function(
    QCss::Pseudo *self,
    const QString *value) {
  self->function = *value;
}

//  reads the data member bool QCss::Pseudo::negated
extern "C" Q_DECL_EXPORT
bool ritual_get_4QCss6Pseudo7negated(QCss::Pseudo *self) {
  return self->negated;
}

//  writes the data member bool QCss::Pseudo::negated
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss6Pseudo7negated(QCss::Pseudo *self, bool value) {
  self->negated = value;
}

//  QList<QCss::Pseudo>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::Pseudo> *ritual_list_make_QCss__Pseudo() {
  return new QList<QCss::Pseudo>();
}

//  void QList<QCss::Pseudo>::append(const QCss::Pseudo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__Pseudo(
    QList<QCss::Pseudo> *self,
    const QCss::Pseudo *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::Pseudo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__Pseudo(const QList<QCss::Pseudo> *self) {
  return self->size();
}

//  const QCss::Pseudo &QList<QCss::Pseudo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::Pseudo *ritual_list_at_QCss__Pseudo(
    const QList<QCss::Pseudo> *self,
    long long index) {
  return new QCss::Pseudo(self->at(index));
}

//  QList<QCss::Pseudo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__Pseudo(QList<QCss::Pseudo> *self) {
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

//  the QMetaType of QCss::Pseudo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Pseudo() {
  return new QMetaType(QMetaType::fromType<QCss::Pseudo>());
}

//  the QMetaType of QList<QCss::Pseudo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__Pseudo() {
  return new QMetaType(QMetaType::fromType<QList<QCss::Pseudo>>());
}

//  the QMetaSequence of QList<QCss::Pseudo>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__Pseudo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::Pseudo>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
